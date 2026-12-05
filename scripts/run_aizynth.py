#!/usr/bin/env python3
"""Run one bounded, local AiZynthFinder attempt on the school computer.

No dependency installation, model download, network client or automatic retry.
CLI/tree format: molecularai.github.io/aizynthfinder/{cli,configuration}.html.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.metadata
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
import traceback
from datetime import datetime, timezone


MODEL = "aizynthfinder"
RAW_PATH = "raw/aizynthfinder/trees.json"


def read_json(path: Path):
    def reject_constant(value):
        raise ValueError(f"Non-finite JSON value is not valid evidence: {value}")
    return json.loads(path.read_text(encoding="utf-8-sig"), parse_constant=reject_constant)


def save_json(path: Path, value):
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalize_trees(trees, start_index: int = 1) -> list[dict]:
    """Convert molecule-root retro trees to forward steps in dependency order.

    Only explicit molecule and reaction nodes are accepted. Missing output is
    handled by read_json, never converted to a successful empty route list.
    Leaf-only trees contain no synthesis and are omitted. No chemistry is added.
    """
    if not isinstance(trees, list):
        raise ValueError("Expected the single-SMILES CLI JSON list of route trees")
    routes = []
    for source_index, tree in enumerate(trees):
        if not isinstance(tree, dict):
            raise ValueError("Each route must be a molecule-root dictionary")
        steps, leaves = [], []
        visited = 0

        def visit_molecule(node, depth=0):
            nonlocal visited
            visited += 1
            if visited > 10000 or depth > 50:
                raise ValueError("Route tree is unexpectedly large or deep")
            if not isinstance(node, dict) or node.get("type") != "mol":
                raise ValueError("Expected a molecule node")
            smi = node.get("smiles")
            if not isinstance(smi, str) or not smi.strip():
                raise ValueError("Molecule node lacks SMILES")
            children = node.get("children", [])
            if not isinstance(children, list):
                raise ValueError("Molecule children must be a list")
            if not children:
                if type(node.get("in_stock")) is not bool:
                    raise ValueError("Leaf lacks an explicit boolean in_stock flag")
                leaves.append({"smiles": smi, "in_stock": node["in_stock"]})
                return None
            if len(children) != 1:
                raise ValueError("One extracted route cannot have multiple alternative reactions at a molecule")
            reaction = children[0]
            if not isinstance(reaction, dict) or reaction.get("type") != "reaction":
                raise ValueError("Expected a reaction node under a product molecule")
            precursors = reaction.get("children")
            if not isinstance(precursors, list) or not precursors:
                raise ValueError("Reaction has no precursor molecule nodes")
            dependencies = []
            for precursor in precursors:
                child_step = visit_molecule(precursor, depth + 1)
                if child_step:
                    dependencies.append(child_step)
            reactants = [precursor["smiles"] for precursor in precursors]
            step_id = f"S{len(steps) + 1:02d}"
            steps.append({
                "step_id": step_id,
                "reaction_smiles": ".".join(reactants) + ">>" + smi,
                "reactants": reactants,
                "product_smiles": smi,
                "depends_on": dependencies,
                "raw_reaction_smiles": reaction.get("smiles"),
            })
            return step_id

        visit_molecule(tree)
        solved = all(leaf["in_stock"] for leaf in leaves)
        for key in ("metadata", "route_metadata"):
            metadata = tree.get(key, {})
            if not isinstance(metadata, dict):
                raise ValueError(f"Route {key} must be an object")
            if "is_solved" in metadata:
                if type(metadata["is_solved"]) is not bool or metadata["is_solved"] != solved:
                    raise ValueError("is_solved metadata disagrees with leaf stock flags")
        if not steps:
            continue
        routes.append({
            "route_id": f"R{start_index + len(routes):02d}",
            "model_id": MODEL,
            "status": "ok" if solved else "partial",
            "target_smiles": tree["smiles"],
            "steps": steps,
            "starting_materials": leaves,
            "raw_path": RAW_PATH,
            "raw_tree_index": source_index,
            "scores": tree.get("scores", {}),
            "score_note": "Search/ranking scores; not a yield or calibrated success probability.",
        })
    return routes


def bounded_limit(limits: dict, key: str, maximum: int) -> int:
    number = limits.get(key, maximum)
    if type(number) is not int or not 1 <= number <= maximum:
        raise ValueError(f"{key} must be an integer from 1 to {maximum}")
    return number


def bounded_config(source: dict, config_dir: Path, limits: dict) -> dict:
    """Copy documented local config forms, resolving paths against source dir."""
    if not isinstance(source, dict):
        raise ValueError("AiZynthFinder config must be a YAML object")
    config = copy.deepcopy(source)

    def local_file(value):
        if not isinstance(value, str) or not value:
            raise ValueError("A local model/stock path must be a nonempty string")
        if "${" in value or "://" in value:
            raise ValueError("Use explicit local file paths, not URLs or unresolved environment placeholders")
        p = Path(value).expanduser()
        p = p if p.is_absolute() else config_dir / p
        p = p.resolve()
        if not p.is_file():
            raise ValueError(f"Required local model/stock file is missing: {p}")
        return str(p)

    for section in ("expansion", "filter", "stock"):
        entries = config.get(section, {})
        if not isinstance(entries, dict):
            raise ValueError(f"{section} must be an object")
        if section in ("expansion", "stock") and not entries:
            raise ValueError(f"Configure at least one local {section} entry")
        for name, value in entries.items():
            if isinstance(value, str):
                entries[name] = local_file(value)
            elif isinstance(value, list) and section == "expansion":
                if len(value) != 2:
                    raise ValueError("Shortcut expansion entries require model and template paths")
                entries[name] = [local_file(item) for item in value]
            elif isinstance(value, dict):
                if value.get("use_remote_models"):
                    raise ValueError("Remote models are disabled in this local runner")
                expected_type = {"expansion": "template-based", "filter": "quick-filter", "stock": "inchiset"}[section]
                if value.get("type", expected_type) != expected_type:
                    raise ValueError(f"This runner supports local {expected_type} entries only; inspect custom models separately")
                required = {"expansion": ("model", "template"), "filter": ("model",), "stock": ("path",)}[section]
                for key in required:
                    value[key] = local_file(value.get(key))
                if value.get("mask"):
                    value["mask"] = local_file(value["mask"])
            else:
                raise ValueError(f"Unsupported {section} entry: {name}")

    search = config.setdefault("search", {})
    if not isinstance(search, dict):
        raise ValueError("search must be an object")
    for config_key, project_key, maximum in (("max_transforms", "max_transforms", 6),
                                            ("iteration_limit", "iteration_limit", 100),
                                            ("time_limit", "time_limit_seconds", 120)):
        search[config_key] = bounded_limit(limits, project_key, maximum)
    search["return_first"] = False
    search["exclude_target_from_stock"] = True
    post = config.setdefault("post_processing", {})
    if not isinstance(post, dict):
        raise ValueError("post_processing must be an object")
    count = bounded_limit(limits, "report_routes", 3)
    post.update({"min_routes": 1, "max_routes": count, "all_routes": False})
    if post.get("route_distance_model"):
        post["route_distance_model"] = local_file(post["route_distance_model"])
    return config


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", required=True, type=Path)
    parser.add_argument("--config", required=True, type=Path, help="Existing local school AiZynthFinder YAML")
    parser.add_argument("--school", action="store_true", help="Explicitly permit inference on the school computer")
    args = parser.parse_args(argv)
    if not args.school:
        parser.error("School-only command. No work was performed; run with --school on the school computer.")
    run_dir = args.run_dir.resolve()
    raw = run_dir / "raw" / MODEL
    if raw.exists():
        parser.error("This run already contains an AiZynthFinder attempt. Preserve it; use a new run ID for an authorized retry.")
    for name in ("target.json", "config.json", "results.json"):
        if not (run_dir / name).is_file():
            parser.error(f"Missing run file {name}; initialize a run first.")
    input_data = read_json(run_dir / "target.json")
    plan = read_json(run_dir / "config.json")
    results = read_json(run_dir / "results.json")
    if any(route.get("model_id") == MODEL for route in results.get("routes", [])):
        parser.error("An imported AiZynthFinder route already exists; refusing to overwrite evidence.")
    raw.mkdir(parents=True, exist_ok=False)
    record = {"model_id": MODEL, "status": "blocked", "started_at": datetime.now(timezone.utc).isoformat(),
              "command": None, "exit_code": None, "wall_seconds": 0,
              "python": sys.version, "python_executable": sys.executable,
              "outer_timeout_seconds": None, "automatic_retries": 0,
              "model_repository": "https://github.com/MolecularAI/aizynthfinder"}
    status, reason, routes = "blocked", "", []
    try:
        import yaml  # school environment only
        from rdkit import Chem  # school environment only

        smiles = input_data["smiles"]
        if "target_smiles" in results and results["target_smiles"] != smiles:
            raise ValueError("Saved results and target SMILES disagree")
        molecule = Chem.MolFromSmiles(smiles)
        if molecule is None:
            raise ValueError("Input SMILES is invalid")
        if input_data.get("inchikey") and Chem.MolToInchiKey(molecule) != input_data["inchikey"]:
            raise ValueError("Input SMILES and InChIKey disagree")
        executable = shutil.which("aizynthcli")
        if not executable:
            raise ValueError("aizynthcli is not installed in the selected school environment")
        source = args.config.expanduser().resolve()
        if not source.is_file():
            raise ValueError("School config file does not exist")
        record["source_config_sha256"] = sha256(source)
        record["source_config_path"] = str(source)
        limits = plan["route_search"]
        timeout = bounded_limit(limits, "outer_timeout_seconds", 600)
        record["outer_timeout_seconds"] = timeout
        config = bounded_config(yaml.safe_load(source.read_text(encoding="utf-8")), source.parent, limits)
        snapshot = raw / "config.used.yml"
        snapshot.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")
        record["effective_config_sha256"] = sha256(snapshot)
        record["package_version"] = importlib.metadata.version("aizynthfinder")
        record["version_source"] = "aizynthfinder distribution in the Python environment running this script"
        record["input_sha256"] = sha256(run_dir / "target.json")
        command = [executable, "--config", str(snapshot), "--smiles", smiles, "--output", str(raw / "trees.json")]
        record["command"] = command
        save_json(raw / "execution.json", record)
        start = time.monotonic()
        status = "failed_execution"
        try:
            with (raw / "stdout.log").open("wb") as stdout, (raw / "stderr.log").open("wb") as stderr:
                completed = subprocess.run(command, cwd=raw, stdin=subprocess.DEVNULL,
                                           stdout=stdout, stderr=stderr, timeout=timeout, check=False)
            record["exit_code"] = completed.returncode
        finally:
            record["wall_seconds"] = round(time.monotonic() - start, 3)
        if completed.returncode:
            raise RuntimeError(f"aizynthcli exited with code {completed.returncode}; inspect stderr.log and stdout.log")
        output = raw / "trees.json"
        if not output.is_file():
            raise ValueError("CLI produced no trees.json, even though its exit code was zero")
        trees = read_json(output)
        next_index = 1 + max([int(route["route_id"][1:]) for route in results.get("routes", [])] or [0])
        routes = normalize_trees(trees, next_index)
        target_key = Chem.MolToInchiKey(molecule)
        for tree in trees:
            root = Chem.MolFromSmiles(tree["smiles"])
            if root is None or Chem.MolToInchiKey(root) != target_key:
                raise ValueError("A raw route root does not match the requested target")
        record["output_sha256"] = sha256(output)
        record["raw_tree_count"] = len(trees)
        record["synthesis_route_count"] = len(routes)
        status = "ok" if routes and all(route["status"] == "ok" for route in routes) else "partial" if routes else "no_route"
        reason = {"ok": "At least one extracted route has all leaf compounds in the configured stock.",
                  "partial": "Extracted synthesis routes contain precursors outside the configured stock.",
                  "no_route": "No synthesis steps were returned within this fixed search budget."}[status]
    except Exception as error:
        reason = f"{type(error).__name__}: {error}"
        (raw / "traceback.txt").write_text(traceback.format_exc(), encoding="utf-8")
        routes = []
    record.update({"status": status, "reason": reason, "ended_at": datetime.now(timezone.utc).isoformat()})
    save_json(raw / "execution.json", record)
    results.setdefault("routes", []).extend(routes)
    results.setdefault("models", []).append({"model_id": MODEL, "status": status,
                                              "version": record.get("package_version"),
                                              "raw_path": "raw/aizynthfinder/execution.json", "reason": reason})
    if status != "ok":
        results.setdefault("failures", []).append({"stage": "routes", "model_id": MODEL, "status": status,
                                                   "reason": reason, "raw_path": "raw/aizynthfinder/execution.json"})
    previous_limits = any(failure.get("stage") == "routes" for failure in results.get("failures", []))
    results.setdefault("stage_status", {})["routes"] = ("partial" if previous_limits else "ok") if results["routes"] else status
    save_json(run_dir / "results.json", results)
    print(f"AiZynthFinder: {status}. {reason}")
    return 2 if status == "blocked" else 3 if status == "failed_execution" else 0


if __name__ == "__main__":
    raise SystemExit(main())
