#!/usr/bin/env python3
"""Offline, source-checked condition adapters and yield-domain evidence import.

No inference, package installation, model download, or network request occurs here.
See docs/MODEL_CONNECTIONS.md for the exact supported upstream formats.
"""
from __future__ import annotations

import argparse
import copy
import csv
import io
import json
import math
import re
import shutil
import sys
from pathlib import Path

from project import (ROOT, ValidationError, contained_path, finite_tree, list_value,
                     nonempty, object_value, read_json, read_small, resolve_run,
                     sha256_bytes, utc_now, validate_results, write_json)

CONDITION_MODELS = ("askcos_context_recommender", "parrot")
YIELD_MODELS = ("rxn_yields", "drfp_regressor")
NEGATIVE = {"blocked", "not_applicable", "unsupported", "failed_execution"}
PRODUCER = "model_io_v1"


def digest_json(value) -> str:
    return sha256_bytes(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                  separators=(",", ":"), allow_nan=False).encode())


def safe_id(value, label="identifier") -> str:
    value = nonempty(value, label)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", value):
        raise ValidationError(f"{label}: use 1–80 letters, digits, underscores or hyphens")
    return value


def finite_number(value, label: str, optional=True):
    if value is None and optional:
        return None
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValidationError(f"{label}: finite number required")
    return value


def csv_number(value: str | None, label: str):
    if value is None or value == "":
        return None
    try:
        return finite_number(float(value), label, optional=False)
    except (ValueError, TypeError) as exc:
        raise ValidationError(f"{label}: invalid numeric CSV field") from exc


def load_run(run_dir, repo_root=ROOT):
    folder = resolve_run(run_dir, repo_root)
    results = read_json(folder / "results.json")
    target = read_json(folder / "target.json")
    validate_results(results, target, folder)
    return folder, results, target


def find_route(results, route_id):
    routes = [r for r in results["routes"] if r["route_id"] == route_id]
    if len(routes) != 1:
        raise ValidationError("Select an existing actual AI route; no route input can be invented")
    route = routes[0]
    if route["model_id"] not in {"aizynthfinder", "synthex"}:
        raise ValidationError("Only recorded AiZynthFinder/SynthEx routes are supported, not literature routes")
    return route


def prepare(run_dir, route_id, selection_reason, repo_root=ROOT):
    """Create one reaction per official input file; preserve an explicit ID map."""
    folder, results, target = load_run(run_dir, repo_root)
    safe_id(route_id, "route_id")
    nonempty(selection_reason, "selection_reason")
    if results.get("selected_route_id") is not None:
        raise ValidationError("This run already has a selected route; do not overwrite its evidence")
    route = find_route(results, route_id)
    destination = contained_path(folder, f"inputs/conditions/{route_id}", "request folder")
    if destination.exists():
        raise ValidationError("Request folder already exists; inspect it rather than overwrite")
    config = read_json(folder / "config.json")
    top_k = config.get("conditions", {}).get("top_k_per_model_per_step", 3)
    if type(top_k) is not int or not 1 <= top_k <= 3:
        raise ValidationError("top_k_per_model_per_step must be 1–3")
    manifest = {
        "format": "project-condition-requests-v1", "created_utc": utc_now(),
        "route_id": route_id, "selection_reason": selection_reason,
        "route_sha256": digest_json(route), "target_id": target["target_id"],
        "top_k": top_k, "steps": [],
        "note": "Prepared inputs only. No condition/yield model has been run.",
        "execution_record_format": "project-model-execution-v1",
    }
    files = {}
    for step in route["steps"]:
        sid = safe_id(step["step_id"], "step_id")
        reaction = step["reaction_smiles"]
        if any(c.isspace() for c in reaction):
            raise ValidationError("Reaction SMILES must occupy one line without whitespace")
        parrot = (reaction + "\n").encode("utf-8")
        # No literature reagents or conditions are injected into the request.
        askcos = (json.dumps({"smiles": reaction, "n_conditions": top_k},
                             ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        inputs = {}
        for model, suffix, content in (("parrot", "parrot.txt", parrot),
                                      ("askcos_context_recommender", "askcos.json", askcos)):
            name = f"{sid}.{suffix}"
            files[name] = content
            inputs[model] = {"path": f"inputs/conditions/{route_id}/{name}",
                             "sha256": sha256_bytes(content)}
            template_name = f"{sid}.{model}.execution.template.json"
            template = {
                "format": "project-model-execution-v1", "model_id": model,
                "executed": False, "exit_code": None, "source_revision": None,
                "checkpoint_identity": None, "checkpoint_sha256": None,
                "started_utc": None, "finished_utc": None, "argv": [],
                "input_sha256": inputs[model]["sha256"], "response_sha256": None,
            }
            files[template_name] = (json.dumps(template, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
            inputs[model]["execution_template_path"] = f"inputs/conditions/{route_id}/{template_name}"
        manifest["steps"].append({"step_id": sid, "reaction_smiles": reaction,
                                  "inputs": inputs})
    table = io.StringIO(newline="")
    writer = csv.writer(table)
    writer.writerow(["route_id", "step_id", "reaction_smiles", "parrot_input", "askcos_request"])
    for step in manifest["steps"]:
        writer.writerow([route_id, step["step_id"], step["reaction_smiles"],
                         step["inputs"]["parrot"]["path"],
                         step["inputs"]["askcos_context_recommender"]["path"]])
    files["step_mapping.csv"] = table.getvalue().encode("utf-8")
    destination.mkdir(parents=True)
    try:
        for name, content in files.items():
            (destination / name).write_bytes(content)
        write_json(destination / "manifest.json", manifest)
        results["selected_route_id"] = route_id
        results["selected_route_reason"] = selection_reason
        results["condition_request_manifest"] = (destination / "manifest.json").relative_to(folder).as_posix()
        validate_results(results, target, folder)
        write_json(folder / "results.json", results)
    except Exception:
        shutil.rmtree(destination)
        raise
    return destination


def planned_step(folder, results, route_id, step_id):
    if results.get("selected_route_id") != route_id:
        raise ValidationError("Use the selected representative route, prepared before inference")
    route = find_route(results, route_id)
    manifest = read_json(contained_path(folder, results["condition_request_manifest"], "request manifest"))
    if manifest.get("route_id") != route_id or manifest.get("route_sha256") != digest_json(route):
        raise ValidationError("The selected route changed after its inputs were prepared")
    matches = [s for s in manifest["steps"] if s["step_id"] == step_id]
    if len(matches) != 1:
        raise ValidationError("Unknown representative-route step")
    step = matches[0]
    for item in step["inputs"].values():
        if sha256_bytes(read_small(contained_path(folder, item["path"], "prepared input"))) != item["sha256"]:
            raise ValidationError("A prepared input file was changed; preserve the original input")
    return step, manifest


def parse_parrot_csv(content: str, top_k=3):
    """Parse official get_output_results CSV for ONE input reaction only.

    Official inference canonicalizes SMILES and drops invalid inputs. One input
    per file prevents positional remapping of the following reaction on a drop.
    """
    reader = csv.DictReader(io.StringIO(content.lstrip("\ufeff"), newline=""))
    required = {"rxn_smiles", "top-k", "catalyst1", "solvent1", "solvent2",
                "reagent1", "reagent2", "scores"}
    if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
        raise ValidationError("Missing or duplicate Parrot CSV column names")
    if not required.issubset(reader.fieldnames) or set(reader.fieldnames) - required - {"temperatures"}:
        raise ValidationError("Unsupported Parrot CSV columns; inspect the installed source")
    rows = list(reader)
    if not rows:
        raise ValidationError("Parrot returned no candidates; record the actual error/empty output")
    canonical_rxn = None
    candidates = []
    for i, row in enumerate(rows):
        if None in row or any(v is None for v in row.values()):
            raise ValidationError("Malformed Parrot CSV row")
        if row["rxn_smiles"]:
            if i != 0:
                raise ValidationError("Import one prepared reaction per file; multiple groups are ambiguous")
            canonical_rxn = nonempty(row["rxn_smiles"], "Parrot rxn_smiles")
            if canonical_rxn.count(">") != 2:
                raise ValidationError("Invalid output reaction SMILES")
        elif i == 0:
            raise ValidationError("First Parrot row must identify its reaction")
        if row["top-k"] != f"top-{i + 1}":
            raise ValidationError("Unexpected/duplicate Parrot ranks; preserve original rank ordering")
        score = csv_number(row["scores"], "Parrot scores")
        temperature = csv_number(row.get("temperatures"), "Parrot temperatures")
        if i > 0 and temperature is not None:
            raise ValidationError("Unsupported Parrot temperature layout; upstream sets it on row one only")
        if i < top_k:
            candidates.append({
                "rank": i + 1, "catalyst": row["catalyst1"] or None,
                "solvents": [row[x] for x in ("solvent1", "solvent2") if row[x]],
                "reagents": [row[x] for x in ("reagent1", "reagent2") if row[x]],
                "temperature_original": temperature, "temperature_unit": None,
                "temperature_scope": "reaction_level_in_first_row" if temperature is not None else None,
                "time_original": None, "time_unit": None, "score": score,
                "score_name": "scores", "raw_row": i + 2,
            })
    return candidates, {"canonical_reaction_smiles": canonical_rxn,
                        "raw_candidate_count": len(rows),
                        "temperature_note": "No unit is encoded in CSV. USPTO config has use_temperature=false. Do not infer a unit or fill other rows."}


def parse_askcos_v2(content: str, top_k=3, raw_predict=False):
    """Actual /api/v2/condition/FP or /predict/FP JSON list; not gateway JSON."""
    try:
        values = json.loads(content.lstrip("\ufeff"))
    except json.JSONDecodeError as exc:
        raise ValidationError("Invalid ASKCOS JSON response") from exc
    finite_tree(values)
    list_value(values, "ASKCOS v2 response")
    if not values:
        raise ValidationError("ASKCOS returned no candidates; preserve response and record a limitation")
    candidates = []
    for index, item in enumerate(values):
        object_value(item, "ASKCOS candidate")
        if raw_predict:
            required = {"reactants", "reagents", "temperature", "reagents_score"}
            if set(item) != required:
                raise ValidationError("Unsupported ASKCOS v2 predict schema")
            agents = []
            for field, role in (("reactants", "REACTANT"), ("reagents", "UNKNOWN")):
                for name, amount in object_value(item[field], field).items():
                    agents.append({"smi_or_name": nonempty(name, field), "role": role,
                                   "amt": finite_number(amount, "ASKCOS amt"), "amt_unit": None})
            score = finite_number(item["reagents_score"], "ASKCOS reagents_score")
        else:
            if not {"agents", "temperature", "score"}.issubset(item) or set(item) - {"agents", "temperature", "score"}:
                raise ValidationError("Unsupported ASKCOS v2 condition schema; gateway wrappers differ")
            agents = []
            for agent in list_value(item["agents"], "ASKCOS agents"):
                object_value(agent, "ASKCOS agent")
                if set(agent) - {"smi_or_name", "role", "amt"}:
                    raise ValidationError("Unknown ASKCOS agent fields")
                name = agent.get("smi_or_name")
                if name is not None:
                    nonempty(name, "smi_or_name")
                role = agent.get("role", "UNKNOWN")
                if role not in {"REACTANT", "REAGENT", "SOLVENT", "CATALYST", "UNKNOWN"}:
                    raise ValidationError("Unknown ASKCOS role; do not silently relabel it")
                agents.append({"smi_or_name": name, "role": role,
                               "amt": finite_number(agent.get("amt"), "ASKCOS amt"),
                               "amt_unit": None})
            score = finite_number(item["score"], "ASKCOS score")
        temperature = finite_number(item["temperature"], "ASKCOS temperature")
        if index < top_k:
            candidates.append({
                "rank": index + 1, "agents": agents,
                "catalyst": [a["smi_or_name"] for a in agents if a["role"] == "CATALYST"],
                "solvents": [a["smi_or_name"] for a in agents if a["role"] == "SOLVENT"],
                "reagents": [a["smi_or_name"] for a in agents if a["role"] == "REAGENT"],
                "unassigned_agents": [a["smi_or_name"] for a in agents if a["role"] == "UNKNOWN"],
                "temperature_original": temperature,
                "temperature_unit": "K" if temperature is not None else None,
                "time_original": None, "time_unit": None, "score": score,
                "score_name": "reagents_score" if raw_predict else "score",
                "raw_index": index,
            })
    return candidates, {"raw_candidate_count": len(values),
                        "temperature_note": "Verified v2 implementation returns kelvin; no Celsius conversion applied.",
                        "agent_note": "Omitted roles remain UNKNOWN. amt is retained without an invented unit."}


def execution_record(path, model_id, expected_input):
    value = read_json(Path(path))
    if value.get("format") != "project-model-execution-v1" or value.get("model_id") != model_id:
        raise ValidationError("Execution metadata must identify the actual model and project format")
    if value.get("executed") is not True or type(value.get("exit_code")) is not int or value["exit_code"] != 0:
        raise ValidationError("Positive import requires an actual successful execution record")
    if value.get("input_sha256") != expected_input["sha256"]:
        raise ValidationError("Executed input hash does not match the saved step input")
    for field in ("source_revision", "checkpoint_identity", "started_utc", "finished_utc"):
        nonempty(value.get(field), field)
    argv = list_value(value.get("argv"), "argv")
    if not argv:
        raise ValidationError("Record the actual command, or API method and endpoint as argv elements")
    for arg in argv:
        nonempty(arg, "argv item")
    checkpoint_hash = value.get("checkpoint_sha256")
    if checkpoint_hash is not None and not re.fullmatch("[0-9a-fA-F]{64}", str(checkpoint_hash)):
        raise ValidationError("checkpoint_sha256 must be a SHA-256 or null, never a guessed value")
    return value


def parser_source_snapshot(model_id):
    """Snapshot the inspected sources shipped beside this adapter's code."""
    path = Path(__file__).resolve().parents[1] / "config/model_sources.json"
    data = read_small(path)
    try:
        source = json.loads(data.decode("utf-8-sig"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise ValidationError("Adapter model_sources.json is invalid") from exc
    object_value(source, "adapter model_sources")
    finite_tree(source)
    models = list_value(source.get("models"), "adapter source models")
    matches = [item for item in models if isinstance(item, dict) and item.get("model_id") == model_id]
    if len(matches) != 1:
        raise ValidationError("Adapter source inventory must identify this model exactly once")
    return {"path": "config/model_sources.json", "sha256": sha256_bytes(data),
            "verified_on": source.get("verified_on"), "model": matches[0],
            "note": "Inspected adapter-source snapshot; not the installed school code/checkpoint version."}


def expected_keys(results, config, stage):
    route = find_route(results, results["selected_route_id"])
    if stage == "conditions":
        options = config.get("conditions", {})
        models = [options.get("primary_model", CONDITION_MODELS[0]),
                  options.get("comparison_model", CONDITION_MODELS[1])]
    else:
        models = config.get("yields", {}).get("model_ids", list(YIELD_MODELS))
    return {(route["route_id"], step["step_id"], model)
            for step in route["steps"] for model in models if model}


def refresh_stage(results, config, stage):
    results["failures"] = [f for f in results["failures"]
                           if not (f.get("created_by") == PRODUCER and f["stage"] == stage)]
    records = results[stage]
    for record in records:
        if record["status"] in NEGATIVE or record["status"] == "partial":
            results["failures"].append({k: record[k] for k in
                                       ("route_id", "step_id", "model_id", "status", "reason", "raw_path")
                                       if k in record} | {"stage": stage, "created_by": PRODUCER})
    actual = {(r["route_id"], r["step_id"], r["model_id"]) for r in records if r["status"] != "not_run"}
    missing = sorted(expected_keys(results, config, stage) - actual)
    if missing:
        results["failures"].append({"stage": stage, "model_id": PRODUCER, "status": "blocked",
                                   "reason": "Representative-route records are still missing: " +
                                   "; ".join("/".join(x) for x in missing),
                                   "raw_path": None, "created_by": PRODUCER})
    failures = [f for f in results["failures"] if f["stage"] == stage]
    positive = any(r["status"] in {"ok", "partial"} for r in records)
    if positive:
        status = "partial" if failures else "ok"
    elif records and not missing and all(r["status"] == "not_applicable" for r in records):
        status = "not_applicable"
    elif records and not missing and all(r["status"] == "failed_execution" for r in records):
        status = "failed_execution"
    else:
        status = "blocked"
    results["stage_status"][stage] = status


def persist_record(folder, results, target, stage, record, artifacts, model_metadata=None):
    identity = (record["route_id"], record["step_id"], record["model_id"])
    if any((r["route_id"], r["step_id"], r["model_id"]) == identity for r in results[stage]):
        raise ValidationError("A result for this step/model already exists; do not overwrite actual evidence")
    relative = f"raw/{stage}/{safe_id(record['model_id'])}/{safe_id(record['route_id'])}/{safe_id(record['step_id'])}"
    destination = contained_path(folder, relative, "model evidence folder")
    if destination.exists():
        raise ValidationError("Model evidence directory already exists; inspect before continuing")
    updated = copy.deepcopy(results)
    record = copy.deepcopy(record)
    record["raw_path"] = f"{relative}/{record.pop('raw_filename')}"
    updated[stage].append(record)
    if model_metadata is not None:
        updated["models"].append({"model_id": record["model_id"], "route_id": record["route_id"],
                                  "step_id": record["step_id"], "raw_path": f"{relative}/provenance.json",
                                  "source_revision": model_metadata.get("source_revision"),
                                  "note": "Recorded school execution/review metadata, not verified by executing the model here."})
        artifacts = dict(artifacts)
        artifacts["provenance.json"] = (json.dumps(model_metadata, ensure_ascii=False, indent=2,
                                                   allow_nan=False) + "\n").encode()
    refresh_stage(updated, read_json(folder / "config.json"), stage)
    destination.mkdir(parents=True)
    try:
        for name, data in artifacts.items():
            if Path(name).name != name:
                raise ValidationError("Artifact names must be simple filenames")
            (destination / name).write_bytes(data)
        validate_results(updated, target, folder)
        write_json(folder / "results.json", updated)
    except Exception:
        shutil.rmtree(destination)
        raise
    return record


def import_conditions(run_dir, route_id, step_id, model_id, response_path,
                      execution_path, response_format=None, repo_root=ROOT):
    folder, results, target = load_run(run_dir, repo_root)
    if model_id not in CONDITION_MODELS:
        raise ValidationError("Unsupported condition model")
    step, manifest = planned_step(folder, results, route_id, step_id)
    execution = execution_record(execution_path, model_id, step["inputs"][model_id])
    data = read_small(Path(response_path))
    if execution.get("response_sha256") != sha256_bytes(data):
        raise ValidationError("Response hash does not match the recorded school execution output")
    try:
        text = data.decode("utf-8-sig")
    except UnicodeError as exc:
        raise ValidationError("Response must be UTF-8") from exc
    if model_id == "parrot":
        if response_format not in {None, "parrot-csv"}:
            raise ValidationError("Parrot requires its official CSV output")
        candidates, notes = parse_parrot_csv(text, manifest["top_k"])
        filename, actual_format = "response.csv", "parrot-csv"
    else:
        actual_format = response_format or "askcos-v2-condition"
        if actual_format not in {"askcos-v2-condition", "askcos-v2-predict"}:
            raise ValidationError("Select the exact ASKCOS v2 endpoint format")
        candidates, notes = parse_askcos_v2(text, manifest["top_k"], actual_format.endswith("predict"))
        filename = "response.json"
    record = {"route_id": route_id, "step_id": step_id, "model_id": model_id,
              "status": "ok", "candidates": candidates, "raw_filename": filename,
              "response_format": actual_format, "normalization_notes": notes,
              "score_note": "Original model score; not a yield or calibrated experimental success probability."}
    if execution.get("checkpoint_sha256") is None:
        record.update(status="partial", reason="Actual output is present; the school checkpoint hash was not recorded.")
    provenance = {"format": "project-condition-import-v1", "execution": execution,
                  "source_revision": execution["source_revision"], "request": step,
                  "response_sha256": sha256_bytes(data), "parser_format": actual_format,
                  "parser_sources": parser_source_snapshot(model_id), "notes": notes}
    return persist_record(folder, results, target, "conditions", record,
                          {filename: data}, provenance)


def validate_yield_review(review, step, route_id, step_id):
    """Project-defined evidence format, deliberately not called an upstream API."""
    if review.get("format") != "project-yield-review-v1":
        raise ValidationError("Expected the explicitly project-defined yield review format")
    if (review.get("route_id"), review.get("step_id"), review.get("reaction_smiles")) != (
            route_id, step_id, step["reaction_smiles"]):
        raise ValidationError("Yield review must identify the exact saved reaction")
    model_id = review.get("model_id")
    if model_id not in YIELD_MODELS:
        raise ValidationError("DRFP alone is not a yield model; use a documented trained regressor")
    applicability = review.get("applicability")
    if applicability not in {"in_domain", "out_of_domain", "unknown"}:
        raise ValidationError("Missing yield applicability assessment")
    for field in ("reaction_family", "training_reaction_family", "training_substrate_scope",
                  "training_condition_scope", "checkpoint_identity", "reason"):
        nonempty(review.get(field), field)
    sources = list_value(review.get("training_sources"), "training_sources")
    if not sources:
        raise ValidationError("Cite actual training/checkpoint evidence; do not guess a scope")
    for source in sources:
        nonempty(source, "training source")
    assessment = object_value(review.get("assessment"), "assessment")
    for field in ("reaction_family_match", "substrate_scope_match", "condition_scope_match"):
        if assessment.get(field) is not None and type(assessment.get(field)) is not bool:
            raise ValidationError("Domain checks must be true, false, or null")
    prediction = review.get("prediction")
    if applicability == "in_domain":
        if any(assessment.get(k) is not True for k in
               ("reaction_family_match", "substrate_scope_match", "condition_scope_match")):
            raise ValidationError("in_domain requires explicit family, substrate and condition review")
        if prediction is not None:
            object_value(prediction, "prediction")
            if contains_literature_label(prediction):
                raise ValidationError("Literature-labelled evidence cannot become a numeric model yield")
            if not re.fullmatch("[0-9a-fA-F]{64}", str(review.get("checkpoint_sha256", ""))):
                raise ValidationError("An in-domain numeric prediction requires the actual checkpoint SHA-256")
            if model_id == "drfp_regressor":
                regressor = object_value(review.get("regressor"), "trained DRFP regressor")
                nonempty(regressor.get("class"), "regressor.class")
                nonempty(regressor.get("training_dataset"), "regressor.training_dataset")
            if prediction.get("format") != "project-recorded-yield-output-v1" or prediction.get("scale") != "percent":
                raise ValidationError("Document the output extraction and percent scale explicitly")
            value = finite_number(prediction.get("value_percent"), "yield percent", optional=False)
            raw_value = finite_number(prediction.get("raw_value"), "raw yield value", optional=False)
            conversion = object_value(prediction.get("scale_conversion"), "scale_conversion")
            nonempty(conversion.get("source"), "scale_conversion.source")
            kind = conversion.get("kind")
            if kind == "identity_percent":
                converted = raw_value
            elif kind == "fraction_to_percent":
                converted = raw_value * 100
            elif kind == "standardized_to_percent":
                mean = finite_number(conversion.get("training_mean"), "training_mean", optional=False)
                std = finite_number(conversion.get("training_std"), "training_std", optional=False)
                if std <= 0:
                    raise ValidationError("training_std must be positive and checkpoint-specific")
                converted = raw_value * std + mean
            else:
                raise ValidationError("Unsupported yield scale conversion; no scale can be guessed")
            if not math.isclose(value, converted, rel_tol=1e-9, abs_tol=1e-9):
                raise ValidationError("value_percent does not agree with the recorded scale conversion")
            if not 0 <= value <= 100:
                raise ValidationError("Out-of-range prediction cannot be clipped or adopted as a percent yield")
            for field in ("raw_path", "extraction", "executed_input", "execution_log_path"):
                nonempty(prediction.get(field), f"prediction.{field}")
            return "ok", value
        return "blocked", None
    if prediction is not None:
        raise ValidationError("Out-of-domain/unknown reviews cannot adopt a numeric prediction; preserve any prior raw output only as excluded evidence")
    return ("not_applicable" if applicability == "out_of_domain" else "blocked"), None


def contains_literature_label(value):
    """Recognize explicit literature labels, including nested JSON records."""
    if isinstance(value, dict):
        if any(isinstance(value.get(key), str) and value[key].strip().casefold() == "literature"
               for key in ("evidence_type", "source_type")):
            return True
        return any(contains_literature_label(item) for item in value.values())
    if isinstance(value, list):
        return any(contains_literature_label(item) for item in value)
    return False


def yield_execution_evidence(folder, results, value):
    """Reject literature in nested source references before copying a snapshot.

    Format, path and content checks prevent known literature from being laundered
    through a review/provenance wrapper. They do not prove an inference occurred.
    """
    from project import evidence_entry
    path = contained_path(folder, value, "yield execution evidence")
    if any(part.casefold() == "literature" for part in Path(value).parts + path.relative_to(folder).parts):
        raise ValidationError("Literature paths cannot supply model yield output or an execution log")
    evidence = evidence_entry(folder, value)
    for record in results["literature"]:
        known = contained_path(folder, record["raw_path"], "literature snapshot")
        if path == known or evidence["sha256"] == record.get("sha256"):
            raise ValidationError("A known literature snapshot cannot supply model yield evidence")
    try:
        parsed = json.loads(evidence["content"].lstrip("\ufeff"))
    except json.JSONDecodeError:
        parsed = None
        if path.suffix.lower() == ".csv":
            rows = csv.DictReader(io.StringIO(evidence["content"].lstrip("\ufeff"), newline=""))
            if rows.fieldnames and {"evidence_type", "source_type"}.intersection(rows.fieldnames):
                parsed = list(rows)
    if contains_literature_label(parsed):
        raise ValidationError("Literature-labelled source content cannot supply model yield evidence")
    return evidence


def import_yield_review(run_dir, route_id, step_id, review_path, repo_root=ROOT):
    folder, results, target = load_run(run_dir, repo_root)
    step, _ = planned_step(folder, results, route_id, step_id)
    data = read_small(Path(review_path))
    review = read_json(Path(review_path))
    status, value = validate_yield_review(review, step, route_id, step_id)
    artifacts = {"review.json": data}
    prediction = review.get("prediction")
    provenance = {"format": "project-yield-import-v1", "review_sha256": sha256_bytes(data),
                  "note": "The importer checks completeness, not chemical validity of the domain judgment."}
    if prediction:
        # Require original output and execution log already inside this run. Both
        # are snapshotted, with hashes and content, inside the provenance JSON
        # referenced by results.models. The bundle includes that complete file.
        for field in ("raw_path", "execution_log_path"):
            evidence = yield_execution_evidence(folder, results, prediction[field])
            provenance[field] = {"path": evidence["path"], "sha256": evidence["sha256"],
                                 "content": evidence["content"]}
    record = {"route_id": route_id, "step_id": step_id, "model_id": review["model_id"],
              "status": status, "value_percent": value, "applicability": review["applicability"],
              "applicable_as_yield_prediction": value is not None,
              "reason": review["reason"], "raw_filename": "review.json"}
    if status == "blocked" and review["applicability"] == "in_domain":
        record["reason"] += " Applicability was reviewed, but no actual prediction was imported."
    return persist_record(folder, results, target, "yields", record, artifacts, provenance)


def record_limitation(run_dir, route_id, step_id, stage, model_id, status, reason,
                      raw_path=None, repo_root=ROOT):
    folder, results, target = load_run(run_dir, repo_root)
    planned_step(folder, results, route_id, step_id)
    models = CONDITION_MODELS if stage == "conditions" else YIELD_MODELS
    if stage not in {"conditions", "yields"} or model_id not in models or status not in NEGATIVE:
        raise ValidationError("Unsupported stage/model/limitation status")
    if stage == "yields" and status == "not_applicable":
        raise ValidationError("Use import-yield-review to document why this checkpoint is out of domain")
    if status == "failed_execution" and raw_path is None:
        raise ValidationError("Actual execution failure requires its original log")
    nonempty(reason, "reason")
    note = {"stage": stage, "model_id": model_id, "route_id": route_id,
            "step_id": step_id, "status": status, "reason": reason,
            "created_utc": utc_now(), "executed": status == "failed_execution"}
    artifacts = {"limitation.json": (json.dumps(note, ensure_ascii=False, indent=2) + "\n").encode()}
    if raw_path:
        data = read_small(Path(raw_path))
        artifacts["original.log"] = data
        # Embed its UTF-8 contents, preserving the standalone original too.
        note["original_log"] = {"sha256": sha256_bytes(data), "content": data.decode("utf-8-sig")}
        artifacts["limitation.json"] = (json.dumps(note, ensure_ascii=False, indent=2) + "\n").encode()
    record = {"route_id": route_id, "step_id": step_id, "model_id": model_id,
              "status": status, "reason": reason, "raw_filename": "limitation.json"}
    if stage == "conditions":
        record["candidates"] = []
    else:
        record.update(value_percent=None, applicability="unknown", applicable_as_yield_prediction=False)
    return persist_record(folder, results, target, stage, record, artifacts)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("prepare", help="Select one actual route and prepare per-step model inputs")
    p.add_argument("--selection-reason", required=True)
    c = commands.add_parser("import-conditions", help="Import a real upstream condition output")
    c.add_argument("--model-id", choices=CONDITION_MODELS, required=True)
    c.add_argument("--response", required=True)
    c.add_argument("--execution-record", required=True)
    c.add_argument("--response-format", choices=("parrot-csv", "askcos-v2-condition", "askcos-v2-predict"))
    y = commands.add_parser("import-yield-review", help="Import a documented domain review / actual yield evidence")
    y.add_argument("--review", required=True)
    l = commands.add_parser("record-limitation", help="Record a real per-step failure or a concrete blocker")
    l.add_argument("--stage", choices=("conditions", "yields"), required=True)
    l.add_argument("--model-id", choices=CONDITION_MODELS + YIELD_MODELS, required=True)
    l.add_argument("--status", choices=sorted(NEGATIVE), required=True)
    l.add_argument("--reason", required=True)
    l.add_argument("--raw", help="Original execution log, mandatory for failed_execution")
    for command in (p, c, y, l):
        command.add_argument("--run-dir", required=True)
        command.add_argument("--route-id", required=True)
        if command is not p:
            command.add_argument("--step-id", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "prepare":
            output = prepare(args.run_dir, args.route_id, args.selection_reason)
            print(f"Prepared {output.relative_to(ROOT)}; no model was run.")
        elif args.command == "import-conditions":
            output = import_conditions(args.run_dir, args.route_id, args.step_id, args.model_id,
                                       args.response, args.execution_record, args.response_format)
            print(json.dumps(output, ensure_ascii=False, indent=2))
        elif args.command == "import-yield-review":
            output = import_yield_review(args.run_dir, args.route_id, args.step_id, args.review)
            print(json.dumps(output, ensure_ascii=False, indent=2))
        else:
            output = record_limitation(args.run_dir, args.route_id, args.step_id, args.stage,
                                       args.model_id, args.status, args.reason, args.raw)
            print(json.dumps(output, ensure_ascii=False, indent=2))
        return 0
    except (ValidationError, OSError, UnicodeError, KeyError, TypeError) as exc:
        print(f"model_io: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
