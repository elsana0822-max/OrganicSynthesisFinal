#!/usr/bin/env python3
"""Move inactive OpenCode handoffs into a hash-verified historical archive.

Dry-run is the default. The operation preserves file bytes and refuses links,
destination collisions, and files outside the integrated run's opencode folder.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "runs" / "celecoxib-20261214-experiment01-askcos-local"
SOURCE = RUN / "opencode"
ARCHIVE = ROOT / "archive" / "historical_handoffs"


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inventory(path: Path) -> list[dict]:
    rows = []
    if path.is_file():
        return [{"relative_path": path.name, "bytes": path.stat().st_size, "sha256": sha(path)}]
    for item in sorted(path.rglob("*")):
        if item.is_symlink() or item.is_junction():
            raise RuntimeError(f"Refusing reparse point: {item}")
        if item.is_file():
            rows.append({"relative_path": item.relative_to(path).as_posix(),
                         "bytes": item.stat().st_size, "sha256": sha(item)})
    return rows


def candidates() -> list[tuple[Path, Path]]:
    moves = []
    for child in sorted(SOURCE.iterdir()):
        if child.name == "current" or child.name == "README.md":
            continue
        if child.is_dir():
            moves.append((child, ARCHIVE / "opencode" / child.name))
        elif child.is_file() and child.name.startswith("solar_pro4_request") and child.suffix.lower() == ".md":
            moves.append((child, ARCHIVE / "requests" / child.name))
    return moves


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true", help="Perform moves; otherwise report a dry run")
    args = parser.parse_args()
    moves = candidates()
    plan = []
    for src, dst in moves:
        if not src.exists():
            raise RuntimeError(f"Source disappeared: {src}")
        if dst.exists():
            raise RuntimeError(f"Archive destination already exists: {dst}")
        plan.append({"source": src.relative_to(ROOT).as_posix(),
                     "destination": dst.relative_to(ROOT).as_posix(),
                     "files": inventory(src)})
    if args.execute:
        for src, dst in moves:
            dst.parent.mkdir(parents=True, exist_ok=True)
            # Same-volume moves preserve bytes and avoid partial-copy ambiguity.
            shutil.move(str(src), str(dst))
        for row in plan:
            moved = ROOT / row["destination"]
            if inventory(moved) != row["files"]:
                raise RuntimeError(f"Post-move inventory mismatch: {moved}")
        ARCHIVE.mkdir(parents=True, exist_ok=True)
        manifest = {"schema_version": 1, "purpose": "Immutable historical report handoffs and request prompts",
                    "source_root": SOURCE.relative_to(ROOT).as_posix(), "moves": plan}
        (ARCHIVE / "archive_manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"status": "archived", "move_count": len(plan),
                          "file_count": sum(len(row["files"]) for row in plan)}, ensure_ascii=False))
    else:
        print(json.dumps({"status": "dry_run", "move_count": len(plan),
                          "file_count": sum(len(row["files"]) for row in plan),
                          "destinations": [row["destination"] for row in plan]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
