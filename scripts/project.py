#!/usr/bin/env python3
"""Small, offline preparation and evidence-bundling tools (Python 3.10+)."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"not_run", "ok", "partial", "no_route", "failed_execution",
            "not_applicable", "blocked", "unsupported"}
STAGES = ("routes", "conditions", "yields")
FAILURE_STATUSES = STATUSES - {"not_run", "ok"}
MAX_FILE_BYTES = 2 * 1024 * 1024
MAX_EVIDENCE_BYTES = 4 * 1024 * 1024
EVIDENCE_SUFFIXES = {".json", ".csv", ".txt", ".log", ".md"}
REQUIRED_FILES = (
    "README.md", "START_HERE.md", "SCHOOL_START.md",
    "skill/synthesis-report/SKILL.md",
    "skill/synthesis-report/references/report-rules.md",
    "config/project.json",
)
INSTRUCTION_FILES = (
    "skill/synthesis-report/SKILL.md",
    "skill/synthesis-report/references/report-rules.md",
)


class ValidationError(ValueError):
    """An incomplete, inconsistent, or unsafe project artifact."""


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def nonempty(value, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{label}: nonempty string required")
    return value


def object_value(value, label: str) -> dict:
    if not isinstance(value, dict):
        raise ValidationError(f"{label}: object required")
    return value


def list_value(value, label: str) -> list:
    if not isinstance(value, list):
        raise ValidationError(f"{label}: list required")
    return value


def finite_tree(value, label="document") -> None:
    if isinstance(value, float) and not math.isfinite(value):
        raise ValidationError(f"{label}: NaN/Infinity is not valid evidence")
    if isinstance(value, dict):
        for key, item in value.items():
            finite_tree(item, f"{label}.{key}")
    elif isinstance(value, list):
        for index, item in enumerate(value):
            finite_tree(item, f"{label}[{index}]")


def contained_path(base: Path, value: str | Path, label: str,
                   allow_absolute: bool = False) -> Path:
    raw = Path(value)
    if not allow_absolute and raw.is_absolute():
        raise ValidationError(f"{label}: use a relative path")
    if ".." in raw.parts or "\\" in str(value):
        raise ValidationError(f"{label}: parent traversal/backslashes are not allowed")
    result = (raw if raw.is_absolute() else base / raw).resolve()
    if not result.is_relative_to(base.resolve()):
        raise ValidationError(f"{label}: path escapes its directory")
    return result


def read_small(path: Path, limit: int = MAX_FILE_BYTES) -> bytes:
    if not path.is_file():
        raise ValidationError(f"Missing file: {path}")
    if path.stat().st_size > limit:
        raise ValidationError(f"File too large (limit {limit} bytes): {path}")
    # Read at most limit+1, also protecting against a file growing after stat().
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValidationError(f"File too large: {path}")
    return data


def read_json(path: Path) -> dict:
    try:
        value = json.loads(read_small(path).decode("utf-8-sig"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise ValidationError(f"Invalid UTF-8 JSON: {path}: {exc}") from exc
    object_value(value, str(path))
    finite_tree(value, str(path))
    return value


def write_json(path: Path, value: dict) -> None:
    text = json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=f".{path.name}.", suffix=".tmp", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(text)
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def validate_target(target: dict) -> None:
    if target.get("schema_version") != 1:
        raise ValidationError("Target schema_version must be 1")
    nonempty(target.get("target_id"), "target_id")
    nonempty(target.get("smiles"), "smiles")
    if any(c in target["smiles"] for c in "\r\n\t"):
        raise ValidationError("Target smiles must be one line without tab characters")


def load_project(repo_root: Path, target_path: str | None = None) -> tuple[dict, dict, Path]:
    config = read_json(repo_root / "config/project.json")
    if config.get("schema_version") != 1:
        raise ValidationError("Project schema_version must be 1")
    configured_path = nonempty(config.get("target_file"), "target_file")
    path = contained_path(repo_root, target_path or configured_path,
                          "target_file", allow_absolute=True)
    if path.suffix != ".json":
        raise ValidationError("target_file must be JSON")
    target = read_json(path)
    validate_target(target)
    report = object_value(config.get("report", {}), "report")
    if "limit_pages" in report:
        pages = report["limit_pages"]
        if type(pages) is not int or not 1 <= pages <= 20:
            raise ValidationError("report.limit_pages must be an integer from 1 to 20")
    return target, config, path


def check_project(repo_root: Path = ROOT, target_path: str | None = None) -> dict:
    for name in REQUIRED_FILES:
        read_small(contained_path(repo_root, name, "required file"))
    target, _, path = load_project(repo_root, target_path)
    return {"status": "preparation_valid", "target_id": target["target_id"],
            "target_file": path.relative_to(repo_root.resolve()).as_posix(),
            "chemical_structure_validated": False, "models_executed": False,
            "note": "PREPARATION ONLY: file checks passed; chemical/model validation has not run."}


def git_head(repo_root: Path) -> str | None:
    try:
        result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=repo_root,
                                capture_output=True, text=True, timeout=3, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return None
    text = result.stdout.strip()
    return text if result.returncode == 0 and re.fullmatch(r"[0-9a-f]{40,64}", text) else None


def init_run(run_id: str, repo_root: Path = ROOT,
             target_path: str | None = None) -> Path:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", run_id):
        raise ValidationError("run_id: use 1–80 letters/digits/underscores/hyphens, starting with a letter/digit")
    target, config, path = load_project(repo_root, target_path)
    runs = contained_path(repo_root, "runs", "runs")
    runs.mkdir(exist_ok=True)
    folder = contained_path(runs, run_id, "run_id")
    try:
        folder.mkdir()
    except FileExistsError as exc:
        raise ValidationError(f"Run already exists; refusing to overwrite: {folder}") from exc
    (folder / "raw").mkdir()
    (folder / "figures").mkdir()
    write_json(folder / "target.json", target)
    write_json(folder / "config.json", config)
    write_json(folder / "manifest.json", {
        "schema_version": 1, "run_id": run_id, "created_utc": utc_now(),
        "source_commit": git_head(repo_root),
        "target_source": path.relative_to(repo_root.resolve()).as_posix(),
        "status": "not_run", "execution_profile": "preparation",
        "note": "Created an empty run; no predictions, model calls, or downloads occurred.",
    })
    write_json(folder / "results.json", {
        "schema_version": 1, "target_id": target["target_id"],
        "target_smiles": target["smiles"],
        "stage_status": {stage: "not_run" for stage in STAGES},
        "routes": [], "conditions": [], "yields": [], "failures": [],
        "literature": [], "models": [],
    })
    return folder


def evidence_entry(run_dir: Path, value: str) -> dict:
    value = nonempty(value, "raw_path")
    path = contained_path(run_dir, value, "raw_path")
    lowered_parts = [p.lower() for p in Path(value).parts]
    if path.suffix.lower() not in EVIDENCE_SUFFIXES or any(
        p.startswith(".env") or p in {"credentials", "secrets", "id_rsa", "id_ed25519"}
        or p.startswith(("credentials.", "secrets.")) for p in lowered_parts
    ):
        raise ValidationError(f"Not an allowed evidence file: {value}")
    data = read_small(path)
    try:
        content = data.decode("utf-8")
    except UnicodeError as exc:
        raise ValidationError(f"Evidence must be UTF-8 text: {value}") from exc
    # Fail closed for common credential formats. This is not a complete secret detector;
    # school users must inspect logs before publishing or sending a bundle to an API.
    patterns = (r"\bsk-[A-Za-z0-9_-]{16,}", r"\bgh[pousr]_[A-Za-z0-9]{20,}",
                r"(?i)authorization\s*[:=]\s*['\"]?bearer\s+[A-Za-z0-9._-]{16,}")
    if any(re.search(pattern, content) for pattern in patterns):
        raise ValidationError(f"Possible credential in evidence; exclude and inspect locally: {value}")
    return {"path": path.relative_to(run_dir.resolve()).as_posix(),
            "sha256": sha256_bytes(data), "content": content}


def validate_results(results: dict, target: dict, run_dir: Path) -> list[dict]:
    """Validate normalized results and return only the referenced raw text evidence."""
    finite_tree(results)
    if results.get("schema_version") != 1:
        raise ValidationError("Results schema_version must be 1")
    if results.get("target_id") != target["target_id"] or results.get("target_smiles") != target["smiles"]:
        raise ValidationError("Results target does not match the saved run target")
    stage_status = object_value(results.get("stage_status"), "stage_status")
    for stage in STAGES:
        if stage_status.get(stage) not in STATUSES:
            raise ValidationError(f"Unknown/missing stage status: {stage}")
    for key in (*STAGES, "failures", "literature", "models"):
        list_value(results.get(key), key)

    paths = set()

    def remember(record: dict, required: bool = False) -> None:
        value = record.get("raw_path")
        if required and not value:
            raise ValidationError("Actual prediction/execution records require raw_path evidence")
        if value is not None:
            paths.add(nonempty(value, "raw_path"))

    failures_by_stage = {stage: [] for stage in STAGES}
    for failure in results["failures"]:
        object_value(failure, "failure")
        stage = failure.get("stage")
        if stage not in STAGES or failure.get("status") not in FAILURE_STATUSES:
            raise ValidationError("Failure requires a valid stage and terminal/partial status")
        nonempty(failure.get("model_id"), "failure.model_id")
        nonempty(failure.get("reason"), "failure.reason")
        remember(failure, failure["status"] in {"no_route", "failed_execution"})
        failures_by_stage[stage].append(failure)

    step_keys = set()
    route_ids = set()
    for route in results["routes"]:
        object_value(route, "route")
        route_id = nonempty(route.get("route_id"), "route_id")
        if route_id in route_ids:
            raise ValidationError(f"Duplicate route_id: {route_id}")
        route_ids.add(route_id)
        nonempty(route.get("model_id"), "route.model_id")
        if route.get("status") not in {"ok", "partial"}:
            raise ValidationError("routes contains actual routes only; put failed searches in failures")
        remember(route, True)
        steps = list_value(route.get("steps"), "route.steps")
        if not steps:
            raise ValidationError("A reported route must contain at least one reaction step")
        for step in steps:
            object_value(step, "step")
            step_id = nonempty(step.get("step_id"), "step_id")
            key = (route_id, step_id)
            if key in step_keys:
                raise ValidationError(f"Duplicate route/step reference: {key}")
            step_keys.add(key)
            rxn = nonempty(step.get("reaction_smiles"), "reaction_smiles")
            if rxn.count(">") != 2 or not rxn.split(">")[0] or not rxn.split(">")[-1]:
                raise ValidationError("reaction_smiles requires reactants>agents>products")
            reactants = list_value(step.get("reactants"), "reactants")
            if not reactants:
                raise ValidationError("Step requires reactants")
            for smiles in reactants:
                nonempty(smiles, "reactant smiles")
            nonempty(step.get("product_smiles"), "product_smiles")

    for stage in ("conditions", "yields"):
        record_ids = set()
        for record in results[stage]:
            object_value(record, stage)
            key = (record.get("route_id"), record.get("step_id"))
            if key not in step_keys:
                raise ValidationError(f"{stage}: unknown route/step reference {key}")
            model_id = nonempty(record.get("model_id"), f"{stage}.model_id")
            record_id = (*key, model_id)
            if record_id in record_ids:
                raise ValidationError(f"Duplicate {stage} result: {record_id}")
            record_ids.add(record_id)
            status = record.get("status")
            if status not in STATUSES:
                raise ValidationError(f"{stage}: invalid status")
            positive = status in {"ok", "partial"}
            remember(record, positive)
            if status in FAILURE_STATUSES:
                nonempty(record.get("reason"), f"{stage}.reason")
            if stage == "conditions":
                candidates = list_value(record.get("candidates"), "condition.candidates")
                if positive != bool(candidates):
                    raise ValidationError("Condition candidates require ok/partial status and vice versa")
            else:
                value = record.get("value_percent")
                applicability = record.get("applicability")
                if applicability not in {"in_domain", "out_of_domain", "unknown"}:
                    raise ValidationError("Yield requires an applicability assessment")
                if value is not None:
                    if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 100:
                        raise ValidationError("Yield must be null or a finite numeric percentage in [0, 100]")
                    if applicability != "in_domain" or not positive:
                        raise ValidationError("Numeric yield requires in_domain and ok/partial status")
                elif positive:
                    raise ValidationError("Missing yield cannot have ok/partial status; use an explicit limitation")

    for stage in STAGES:
        status = stage_status[stage]
        positive_records = [r for r in results[stage] if r.get("status") in {"ok", "partial"}]
        if status in {"ok", "partial"} and not positive_records:
            raise ValidationError(f"Stage {stage} is {status} but has no actual predictions")
        if status == "not_run" and (results[stage] or failures_by_stage[stage]):
            raise ValidationError(f"Stage {stage} has records but is marked not_run")
        if status in FAILURE_STATUSES and not failures_by_stage[stage]:
            raise ValidationError(f"Stage {stage} requires a failure/limitation reason")
        if status not in {"ok", "partial", "not_run"} and positive_records:
            raise ValidationError(f"Stage {stage} has positive outputs; mark partial or ok")
        if status == "ok" and failures_by_stage[stage]:
            raise ValidationError(f"Stage {stage} has limitations; use partial")

    # Optional raw references in model inventory/literature are included explicitly.
    for record in results["models"] + results["literature"]:
        object_value(record, "model/literature record")
        remember(record)
    evidence = [evidence_entry(run_dir, path) for path in sorted(paths)]
    if sum(len(entry["content"].encode("utf-8")) for entry in evidence) > MAX_EVIDENCE_BYTES:
        raise ValidationError("Referenced evidence exceeds the 4 MiB bundle limit")
    return evidence


def resolve_run(run_dir: str | Path, repo_root: Path = ROOT) -> Path:
    folder = contained_path(repo_root, run_dir, "run directory", allow_absolute=True)
    runs = contained_path(repo_root, "runs", "runs")
    if folder == runs or not folder.is_relative_to(runs):
        raise ValidationError("Run directory must be a child of this repository's runs/")
    if not folder.is_dir():
        raise ValidationError(f"Missing run directory: {folder}")
    return folder


def build_bundle(run_dir: str | Path, repo_root: Path = ROOT) -> dict:
    folder = resolve_run(run_dir, repo_root)
    target = read_json(folder / "target.json")
    validate_target(target)
    config = read_json(folder / "config.json")
    manifest = read_json(folder / "manifest.json")
    results = read_json(folder / "results.json")
    evidence = validate_results(results, target, folder)
    instructions = []
    for path in INSTRUCTION_FILES:
        data = read_small(contained_path(repo_root, path, "instruction file"))
        instructions.append({"path": path, "sha256": sha256_bytes(data),
                             "content": data.decode("utf-8")})
    return {
        "schema_version": 1, "run_id": manifest.get("run_id", folder.name),
        "created_utc": utc_now(),
        "ready_for_report": all(results["stage_status"][s] != "not_run" for s in STAGES),
        "target": target, "config": config, "manifest": manifest,
        "results": results, "instructions": instructions, "evidence": evidence,
        "note": "Readiness checks provenance structure, not chemical validity or experimental success.",
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="Offline file checks; no installs or model calls")
    check.add_argument("--target", help="Repository JSON path; default config target_file")
    init = sub.add_parser("init-run", help="Create a new empty evidence folder")
    init.add_argument("--run-id", required=True)
    init.add_argument("--target", help="Repository JSON path; default config target_file")
    bundle = sub.add_parser("bundle", help="Validate and assemble explicit evidence for Solar")
    bundle.add_argument("--run-dir", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "check":
            print(json.dumps(check_project(target_path=args.target), ensure_ascii=False, indent=2))
        elif args.command == "init-run":
            folder = init_run(args.run_id, target_path=args.target)
            print(f"Prepared {folder.relative_to(ROOT)}; all stages are not_run.")
        else:
            content = build_bundle(args.run_dir)
            folder = resolve_run(args.run_dir)
            write_json(folder / "report_bundle.json", content)
            print(f"Prepared {folder.relative_to(ROOT)}/report_bundle.json")
            print(f"ready_for_report={content['ready_for_report']} (no model/API calls made)")
        return 0
    except (ValidationError, OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
