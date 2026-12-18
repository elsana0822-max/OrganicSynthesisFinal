#!/usr/bin/env python3
"""Create a bounded, hash-verified Experiment01-08 handoff archive."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import zipfile
from pathlib import Path

from opencode_handoff import select_latest_verified_handoff

REPO = Path(__file__).resolve().parents[1]
RUN = REPO / "runs" / "celecoxib-20261214-experiment01-askcos-local"
LATEST_SELECTION = select_latest_verified_handoff(repo_root=REPO)
LATEST_PREPARATION = "runs/celecoxib-20261214-experiment01-askcos-local/opencode/current"
LATEST_REQUEST = REPO / "prompts/REPORT_IN_OPEN_CODE.md"
OUTDIR = REPO.parent.parent / "handoff"
ARCHIVE = OUTDIR / "OrganicSynthesis_Final_Handoff.zip"
EXTERNAL = OUTDIR / "OrganicSynthesis_Final_Handoff.manifest.json"
INTERNAL = "HANDOFF_MANIFEST.json"
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "envs", "models", "checkpoints", "datasets", "cache", "cache_dir", "node_modules", "archive", "final", "staging"}
SKIP_NAMES = {".env", ".env.local", "credentials.json"}
SKIP_SUFFIXES = {".zip", ".pt", ".pth", ".ckpt", ".pkl", ".pickle", ".onnx", ".safetensors", ".exe", ".dll"}
SECRET_PATTERNS = [
    re.compile(rb"\bAIza[0-9A-Za-z_-]{30,}\b"),
    re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(rb"sk-[A-Za-z0-9_-]{24,}"),
    re.compile(rb"(?i)authorization\s*[:=]\s*['\"]?bearer\s+[A-Za-z0-9._-]{16,}"),
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def run_git(*args: str) -> str:
    proc = subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, check=True, timeout=40)
    return proc.stdout.strip()


def safe_file(path: Path) -> bool:
    rel = path.relative_to(REPO)
    return not any(x.lower() in SKIP_DIRS for x in rel.parts) and path.name.lower() not in SKIP_NAMES and path.suffix.lower() not in SKIP_SUFFIXES and path.stat().st_size <= 30 * 1024 * 1024


def files_under(rel: str) -> set[Path]:
    path = REPO / rel
    if not path.exists():
        return set()
    # Package only files committed to this repository. This prevents unrelated
    # untracked local captures or scratch data from silently entering handoff.
    tracked = set(run_git("ls-files", "--", rel).splitlines())
    if path.is_file():
        return {path} if rel.replace("\\", "/") in tracked and safe_file(path) else set()
    return {REPO / name for name in tracked
            if (REPO / name).is_file() and safe_file(REPO / name)}


paths: set[Path] = set()
for rel in [
    "README.md", "START_HERE.md", "OPEN_CODE_START.md", "SCHOOL_START.md", "AGENTS.md",
    "FINAL_PREFLIGHT_REPORT.md",
    "verification/report_authoring_control/incident_v14.json", "verification/report_authoring_efficiency",
    "config/project.json", "config/model_sources.json", "inputs/celecoxib.json",
    "docs/STATUS.md", "docs/COURSE_ALIGNMENT.md", "docs/MODEL_CONNECTIONS.md", "docs/REQUIREMENTS.md",
    "skill/synthesis-report", "scripts/project.py", "scripts/model_io.py", "scripts/render_report.py",
    "scripts/report_layout_gate.py", "scripts/report_content_gate.py", "scripts/report_semantic_checks.py", "scripts/word_page_gate.ps1",
    "scripts/run_aizynth.py", "scripts/draw_structures.py", "scripts/draw_full_route.py", "scripts/solar_report.py", "scripts/prepare_solar_pro4_request.py", "scripts/opencode_handoff.py", "scripts/finalize_experiment08.py",
    "scripts/package_experiment08_handoff.py", "scripts/current_report_handoff.py",
    "scripts/build_report_authoring_materials.py", "scripts/experiment05_make_figures.py",
    "scripts/archive_historical_handoffs.py", "scripts/verify_historical_handoffs.py",
    "scripts/finalize_report.py", "scripts/evidence_paths.py", "scripts/review_mechanics.py",
    "tests", "report", "templates", "literature",
    "prompts/REPORT_IN_OPEN_CODE.md", "school_handoff",
    "runs/celecoxib-20261214-experiment01-askcos-local/target.json",
    "runs/celecoxib-20261214-experiment01-askcos-local/config.json",
    "runs/celecoxib-20261214-experiment01-askcos-local/manifest.json",
    "runs/celecoxib-20261214-experiment01-askcos-local/results.json",
    "runs/celecoxib-20261214-experiment01-askcos-local/model_status.csv",
    "runs/celecoxib-20261214-experiment01-askcos-local/run_origin.json",
    "runs/celecoxib-20261214-experiment01-askcos-local/report_bundle.json",
    "runs/celecoxib-20261214-experiment01-askcos-local/raw",
    "runs/celecoxib-20261214-experiment01-askcos-local/analysis",
    "runs/celecoxib-20261214-experiment01-askcos-local/inputs",
    "runs/celecoxib-20261214-experiment01-askcos-local/logs",
    "runs/celecoxib-20261214-experiment01-askcos-local/verification",
    "runs/celecoxib-20261214-experiment01-askcos-local/opencode/current",
    LATEST_REQUEST.relative_to(REPO).as_posix(),
    LATEST_PREPARATION,
]:
    paths.update(files_under(rel))

for required in (REPO / LATEST_PREPARATION, LATEST_REQUEST):
    if required.is_file() and required.relative_to(REPO).as_posix() not in {
        p.relative_to(REPO).as_posix() for p in paths
    }:
        raise SystemExit(f"Required latest handoff file is not tracked or packageable: {required}")

head = run_git("rev-parse", "HEAD")
remote = run_git("ls-remote", "origin", "refs/heads/main").split()[0]
if remote != head:
    raise SystemExit(f"Remote main {remote} does not match local HEAD {head}")

entries = []
for path in sorted(paths, key=lambda p: p.relative_to(REPO).as_posix().lower()):
    data = path.read_bytes()
    if any(pattern.search(data) for pattern in SECRET_PATTERNS):
        raise SystemExit(f"Possible secret detected in {path.relative_to(REPO)}; archive not written")
    entries.append({"path": path.relative_to(REPO).as_posix(), "bytes": len(data), "sha256": sha(data)})

bundle = RUN / "report_bundle.json"
report_copy = next((p for p in paths if p.name == "report_bundle.json" and p.parent == RUN), None)
if report_copy is None or report_copy.read_bytes() != bundle.read_bytes():
    raise SystemExit("The packaged report bundle is not the current run bundle")
handoff_bundle = REPO / LATEST_PREPARATION / "report_bundle.json"
if not handoff_bundle.is_file() or handoff_bundle.read_bytes() != bundle.read_bytes():
    raise SystemExit("The current report handoff bundle differs from the standalone run bundle")

internal = {
    "format": "organic-synthesis-handoff-v1", "project": "OrganicSynthesisFinal",
    "experiments": "Experiment01-Experiment08", "source_git_commit": head,
    "remote_main_commit": remote, "remote_main_matches_source_commit": head == remote,
    "report_bundle_sha256": sha(bundle.read_bytes()), "files": entries,
    "excluded": ["model weights", "virtual environments", "datasets with unclear redistribution rights", "installation executables", "cache folders", "credentials", "final report body"],
}
internal_data = (json.dumps(internal, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
OUTDIR.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
    for p in sorted(paths, key=lambda p: p.relative_to(REPO).as_posix().lower()):
        zf.write(p, p.relative_to(REPO).as_posix())
    zf.writestr(INTERNAL, internal_data)

with zipfile.ZipFile(ARCHIVE) as zf:
    if zf.testzip():
        raise SystemExit("ZIP CRC verification failed")
    for entry in entries:
        data = zf.read(entry["path"])
        if len(data) != entry["bytes"] or sha(data) != entry["sha256"]:
            raise SystemExit(f"ZIP member hash mismatch: {entry['path']}")
    if sha(zf.read("runs/celecoxib-20261214-experiment01-askcos-local/report_bundle.json")) != internal["report_bundle_sha256"]:
        raise SystemExit("ZIP report bundle differs from the external report bundle")
    if sha(zf.read(f"{LATEST_PREPARATION}/report_bundle.json")) != internal["report_bundle_sha256"]:
        raise SystemExit("ZIP Solar handoff bundle differs from the report bundle")
    if json.loads(zf.read(INTERNAL).decode("utf-8")) != internal:
        raise SystemExit("Internal ZIP manifest mismatch")

external = {
    "archive": str(ARCHIVE), "archive_bytes": ARCHIVE.stat().st_size,
    "archive_sha256": sha(ARCHIVE.read_bytes()), "internal_manifest_sha256": sha(internal_data),
    "report_bundle": str(bundle), "report_bundle_sha256": sha(bundle.read_bytes()),
    "source_git_commit": head, "remote_main_commit": remote, "remote_main_matches_source_commit": head == remote,
    "file_count": len(entries), "verified_zip_crc": True, "verified_entry_hashes": True,
    "contains_final_report": False, "contains_solar_pro4_call": False,
}
EXTERNAL.write_text(json.dumps(external, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(external, ensure_ascii=False, indent=2))
