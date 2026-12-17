#!/usr/bin/env python3
"""Verify preserved handoff bytes and report any unavailable pre-move hashes."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "archive/historical_handoffs"


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def git_historical_bytes(relative_path: str) -> tuple[str | None, bytes | None]:
    found = subprocess.run(["git", "log", "--all", "-1", "--format=%H", "--", relative_path],
                          cwd=ROOT, capture_output=True, check=False)
    commit = found.stdout.decode("ascii", "ignore").strip() if found.returncode == 0 else ""
    if not commit:
        return None, None
    blob = subprocess.run(["git", "show", f"{commit}:{relative_path}"], cwd=ROOT,
                          capture_output=True, check=False)
    return (commit, blob.stdout) if blob.returncode == 0 else (None, None)


def verify(comparison_root: Path | None = None) -> dict:
    migration = json.loads((ARCHIVE / "archive_manifest.json").read_text(encoding="utf-8-sig"))
    records = []
    preverified_files = 0
    unavailable_pre_hashes = 0
    for move in migration["moves"]:
        destination = ROOT / move["destination"]
        if not destination.exists():
            raise RuntimeError(f"Archived item missing: {move['destination']}")
        previous = {row["relative_path"]: row for row in move.get("files", [])}
        if destination.is_dir():
            actual = []
            for path in sorted(destination.rglob("*")):
                if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
                    raise RuntimeError(f"Archive contains a reparse point: {path}")
                if path.is_file():
                    relative = path.relative_to(destination).as_posix()
                    current = {"relative_path": relative, "bytes": path.stat().st_size, "sha256": sha(path)}
                    prior = previous.get(relative)
                    if prior and prior != current:
                        raise RuntimeError(f"Pre/post move hash differs: {move['destination']}/{relative}")
                    if prior:
                        preverified_files += 1
                    actual.append(current)
            if len(previous) and actual != sorted(previous.values(), key=lambda x: x["relative_path"]):
                raise RuntimeError(f"Archived directory file inventory differs: {move['destination']}")
            records.extend({"path": f"{move['destination']}/{item['relative_path']}",
                            "bytes": item["bytes"], "sha256": item["sha256"],
                            "pre_move_hash_verified": item["relative_path"] in previous}
                           for item in actual)
        else:
            relative = destination.name
            prior = previous.get(relative)
            current = {"relative_path": relative, "bytes": destination.stat().st_size, "sha256": sha(destination)}
            comparison_match = False
            git_commit = None
            git_match = False
            if not prior:
                git_commit, historic = git_historical_bytes(move["source"])
                git_match = historic is not None and len(historic) == current["bytes"] and hashlib.sha256(historic).hexdigest() == current["sha256"]
                comparison_match = git_match
            if not prior and comparison_root is not None:
                candidate = comparison_root / "runs" / "celecoxib-20261214-experiment01-askcos-local" / "opencode" / relative
                comparison_match = comparison_match or (candidate.is_file() and candidate.stat().st_size == current["bytes"] and sha(candidate) == current["sha256"])
            if prior and prior != current:
                raise RuntimeError(f"Pre/post move hash differs: {move['destination']}")
            if prior or comparison_match:
                preverified_files += 1
            else:
                unavailable_pre_hashes += 1
            records.append({"path": move["destination"], "bytes": current["bytes"],
                            "sha256": current["sha256"],
                            "pre_move_hash_verified": bool(prior or comparison_match),
                            "comparison_baseline": "archive_manifest_pre_move_inventory" if prior else ("git_history_blob_match" if git_match else ("read_only_clone_matching_sha256" if comparison_match else None)),
                            "matching_git_commit": git_commit if git_match else None,
                            "move_method": "same_volume_rename; original pre-move leaf-file hash was not captured" if not (prior or comparison_match) else "sha256_match"})

    generation_checks = []
    generations = ARCHIVE / "current-generations"
    if generations.exists():
        for manifest_path in sorted(generations.glob("*/preservation_manifest.json")):
            generation = manifest_path.parent
            manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
            matches = 0
            for relative, expected in manifest["files"].items():
                path = generation / relative
                actual = {"bytes": path.stat().st_size, "sha256": sha(path)} if path.is_file() else None
                if actual != expected:
                    raise RuntimeError(f"Current generation preservation mismatch: {path}")
                matches += 1
            generation_checks.append({"path": generation.relative_to(ROOT).as_posix(),
                                      "files_verified": matches, "status": "PASS"})

    return {"schema_version": 1, "verified_at_utc": datetime.now(timezone.utc).isoformat(),
            "status": "PASS_WITH_PRE_MOVE_HASH_GAP" if unavailable_pre_hashes else "PASS",
            "migration_move_entries": len(migration["moves"]),
            "current_file_count": len(records), "pre_post_hash_verified_file_count": preverified_files,
            "pre_move_leaf_hash_unavailable_count": unavailable_pre_hashes,
            "current_generations": generation_checks,
            "files": sorted(records, key=lambda x: x["path"].casefold()),
            "limitation": "A same-volume rename preserves bytes, but leaf request prompts had no captured pre-move hash due to the initial inventory helper treating a file as an empty directory. Their current SHA-256 values are recorded; no before/after hash equality is claimed for those leaves." if unavailable_pre_hashes else None}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/report_authoring_control/archive_integrity.json")
    parser.add_argument("--comparison-root", type=Path, help="Optional read-only checkout for recovering a matching pre-move leaf hash")
    args = parser.parse_args()
    try:
        result = verify(args.comparison_root.resolve() if args.comparison_root else None)
        manifest_path = ARCHIVE / "archive_manifest.json"
        migration = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
        by_path = {item["path"]: item for item in result["files"]}
        for move in migration["moves"]:
            destination = move["destination"].rstrip("/")
            move_files = [item for item in result["files"]
                          if item["path"] == destination or item["path"].startswith(destination + "/")]
            move["post_move_inventory"] = [
                {key: item.get(key) for key in ("path", "bytes", "sha256", "pre_move_hash_verified", "comparison_baseline", "matching_git_commit")}
                for item in move_files]
            move["pre_move_hash_status"] = (
                "verified_for_all_files" if move_files and all(item["pre_move_hash_verified"] for item in move_files)
                else "pre_move_hash_unavailable_for_some_leaf_files" if move_files
                else "no_files_found")
        manifest_path.write_text(json.dumps(migration, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        result["archive_manifest_sha256"] = sha(manifest_path)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: v for k, v in result.items() if k != "files"}, ensure_ascii=False, indent=2))
        return 0
    except (OSError, KeyError, ValueError, RuntimeError) as exc:
        print(f"FAIL: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
