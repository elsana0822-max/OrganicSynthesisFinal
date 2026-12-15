#!/usr/bin/env python3
"""Create and verify the bounded Experiment01-07 handoff archive."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RUN = REPO / "runs" / "celecoxib-20261214-experiment01-askcos-local"
WORKSPACE = REPO.parent.parent
OUTDIR = WORKSPACE / "handoff"
ARCHIVE = OUTDIR / "OrganicSynthesisFinal_Experiment07_Handoff.zip"
EXTERNAL_MANIFEST = OUTDIR / "OrganicSynthesisFinal_Experiment07_Handoff.manifest.json"
INTERNAL_MANIFEST = "HANDOFF_MANIFEST.json"
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "envs", "models", "checkpoints", "datasets", "cache", "cache_dir", "node_modules"}
SKIP_NAMES = {".env", ".env.local", "credentials.json"}
SKIP_SUFFIXES = {".zip", ".pt", ".pth", ".ckpt", ".pkl", ".pickle", ".onnx", ".safetensors", ".exe", ".dll"}
SECRET_PATTERNS = [
    re.compile(rb"\bAIza[0-9A-Za-z_-]{30,}\b"),
    re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(rb"\bsk-[A-Za-z0-9_-]{24,}\b"),
    re.compile(rb"(?i)authorization\s*[:=]\s*['\"]?bearer\s+[A-Za-z0-9._-]{16,}"),
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_head() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True, check=True)
    return proc.stdout.strip()


def remote_main() -> str:
    proc = subprocess.run(["git", "ls-remote", "origin", "refs/heads/main"], cwd=REPO,
                          capture_output=True, text=True, check=True, timeout=30)
    line = proc.stdout.strip().splitlines()
    if not line:
        raise RuntimeError("Could not verify remote origin/main")
    return line[0].split()[0]


def safe_file(path: Path) -> bool:
    rel = path.relative_to(REPO)
    if any(part.lower() in SKIP_DIRS for part in rel.parts):
        return False
    if path.name.lower() in SKIP_NAMES or path.suffix.lower() in SKIP_SUFFIXES:
        return False
    if path.stat().st_size > 30 * 1024 * 1024:
        return False
    return True


def files_under(relative: str) -> set[Path]:
    base = REPO / relative
    if not base.exists():
        return set()
    if base.is_file():
        return {base} if safe_file(base) else set()
    return {p for p in base.rglob("*") if p.is_file() and safe_file(p)}


paths: set[Path] = set()
for rel in [
    "README.md", "START_HERE.md", "AGENTS.md", "SCHOOL_START.md",
    "config/project.json", "config/model_sources.json", "inputs/celecoxib.json",
    "docs/STATUS.md", "docs/COURSE_ALIGNMENT.md", "docs/MODEL_CONNECTIONS.md",
    "skill/synthesis-report", "scripts/project.py", "scripts/model_io.py",
    "scripts/render_report.py", "scripts/prepare_solar_pro4_request.py",
    "scripts/opencode_handoff.py", "scripts/finalize_experiment07.py",
    "scripts/package_experiment07_handoff.py", "tests",
    "report", "templates", "prompts", "literature", "school_handoff",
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
]:
    paths.update(files_under(rel))

# Only the latest Experiment07 Solar request is included; earlier drafts stay in the repository history/worktree.
request = RUN / "opencode" / "solar_pro4_request_experiment07_pending_v8.md"
if request.is_file():
    paths.add(request)

OUTDIR.mkdir(parents=True, exist_ok=True)
entries = []
for path in sorted(paths, key=lambda p: p.relative_to(REPO).as_posix().lower()):
    data = path.read_bytes()
    if any(pattern.search(data) for pattern in SECRET_PATTERNS):
        raise RuntimeError(f"Possible secret found; excluded archive creation: {path.relative_to(REPO)}")
    entries.append({"path": path.relative_to(REPO).as_posix(), "bytes": len(data), "sha256": sha(data)})

source_commit = git_head()
remote_commit = remote_main()
if remote_commit != source_commit:
    raise RuntimeError(f"origin/main ({remote_commit}) does not match local HEAD ({source_commit})")
internal = {
    "format": "organic-synthesis-handoff-v1",
    "project": "OrganicSynthesisFinal",
    "experiments": "Experiment01-Experiment07",
    "source_git_commit": source_commit,
    "remote_main_commit": remote_commit,
    "remote_main_matches_source_commit": remote_commit == source_commit,
    "files": entries,
    "excluded": ["model weights", "virtual environments", "installation executables", "cache folders", "credentials"],
}
internal_bytes = (json.dumps(internal, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
with zipfile.ZipFile(ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
    for path in sorted(paths, key=lambda p: p.relative_to(REPO).as_posix().lower()):
        archive.write(path, path.relative_to(REPO).as_posix())
    archive.writestr(INTERNAL_MANIFEST, internal_bytes)

with zipfile.ZipFile(ARCHIVE) as archive:
    bad = archive.testzip()
    if bad:
        raise RuntimeError(f"ZIP CRC error: {bad}")
    for item in entries:
        data = archive.read(item["path"])
        if len(data) != item["bytes"] or sha(data) != item["sha256"]:
            raise RuntimeError(f"Archive entry integrity mismatch: {item['path']}")
    embedded = json.loads(archive.read(INTERNAL_MANIFEST).decode("utf-8"))
    if embedded != internal:
        raise RuntimeError("Internal manifest does not match packaged file index")

external = {
    "archive": str(ARCHIVE),
    "archive_bytes": ARCHIVE.stat().st_size,
    "archive_sha256": sha(ARCHIVE.read_bytes()),
    "internal_manifest_sha256": sha(internal_bytes),
    "source_git_commit": source_commit,
    "remote_main_commit": remote_commit,
    "remote_main_matches_source_commit": remote_commit == source_commit,
    "file_count": len(entries),
    "verified_zip_crc": True,
    "verified_entry_hashes": True,
    "contains_final_report": False,
    "contains_solar_pro4_call": False,
}
EXTERNAL_MANIFEST.write_text(json.dumps(external, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(external, ensure_ascii=False, indent=2))
