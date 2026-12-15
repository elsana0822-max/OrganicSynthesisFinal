#!/usr/bin/env python3
"""Build a safe, reproducible Experiment06 follow-up handoff archive."""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path(r"C:\OrganicSynthesisWorkspace\handoff\OrganicSynthesis_Experiment06_Handoff.zip")
FORBIDDEN_PARTS = {".git", "environments", "models", "datasets", "cache", "vendor", ".venv", "venv", "__pycache__"}
FORBIDDEN_SUFFIXES = {".exe", ".msi", ".parquet", ".npz", ".pt", ".pth", ".ckpt", ".pkl", ".pickle", ".whl", ".zip"}
SECRET_PATTERNS = (re.compile(rb"AIza[0-9A-Za-z_-]{30,}"), re.compile(rb"gh[pousr]_[A-Za-z0-9]{20,}"), re.compile(rb"sk-[A-Za-z0-9_-]{20,}"))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def tracked_files() -> list[Path]:
    result = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True)
    paths = [ROOT / Path(part.decode("utf-8")) for part in result.stdout.split(b"\0") if part]
    return paths


def included(path: Path) -> bool:
    rel = path.relative_to(ROOT)
    if any(part.lower() in FORBIDDEN_PARTS for part in rel.parts):
        return False
    if path.suffix.lower() in FORBIDDEN_SUFFIXES or path.is_symlink() or not path.is_file():
        return False
    if rel.as_posix() == "smile.wmf":
        return False
    # Keep the current immutable Solar request only; earlier pending drafts are not needed.
    if "opencode" in rel.parts and path.name != "solar_pro4_request_experiment06_final_pending.md":
        return False
    return True


def main() -> None:
    files = sorted((p for p in tracked_files() if included(p)), key=lambda p: p.relative_to(ROOT).as_posix())
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    temp = OUTPUT.with_suffix(".zip.tmp")
    if temp.exists():
        raise FileExistsError(temp)
    names: list[str] = []
    with zipfile.ZipFile(temp, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path in files:
            data = path.read_bytes()
            if any(pattern.search(data) for pattern in SECRET_PATTERNS):
                raise RuntimeError(f"Credential scan blocked archive entry: {path.relative_to(ROOT)}")
            name = path.relative_to(ROOT).as_posix()
            archive.writestr(name, data)
            names.append(name)
    with zipfile.ZipFile(temp, "r") as archive:
        bad = archive.testzip()
        if bad:
            raise RuntimeError(f"ZIP CRC failed: {bad}")
        if len(names) != len(set(names)):
            raise RuntimeError("Duplicate ZIP members")
        for name in archive.namelist():
            if Path(name).suffix.lower() in FORBIDDEN_SUFFIXES:
                raise RuntimeError(f"Forbidden archive payload: {name}")
    os.replace(temp, OUTPUT)
    digest = sha(OUTPUT.read_bytes())
    receipt = {
        "format": "experiment06-followup-handoff-v1",
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "path": str(OUTPUT),
        "sha256": digest,
        "bytes": OUTPUT.stat().st_size,
        "members": len(names),
        "zip_integrity": "passed",
        "credential_scan": "no matches",
        "excluded": ["model weights", "virtual environments", "installer archives/executables", "large datasets", "API credentials", "temporary working files"],
        "member_manifest": names,
    }
    OUTPUT.with_suffix(".manifest.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: receipt[k] for k in ("path", "sha256", "bytes", "members", "zip_integrity", "credential_scan")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
