#!/usr/bin/env python3
"""Create/verify the one active report handoff at opencode/current.

Older current generations are preserved under archive/historical_handoffs and
are never searched as fallbacks. This command is offline and makes no model call.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

from opencode_handoff import (DEFAULT_RUN, check_handoff, prepare_handoff,
                              probe_version, select_latest_verified_handoff)
from project import ROOT, ValidationError, read_json, sha256_bytes, write_json

RUN = ROOT / DEFAULT_RUN
CURRENT = RUN / "opencode/current"
REQUEST = ROOT / "prompts/REPORT_IN_OPEN_CODE.md"
ARCHIVE = ROOT / "archive/historical_handoffs/current-generations"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def archive_current() -> Path | None:
    if not CURRENT.exists():
        return None
    if CURRENT.is_symlink() or not CURRENT.is_dir():
        raise ValidationError("Current handoff is not a plain directory; refusing to replace it")
    snapshot = {}
    for path in sorted(CURRENT.rglob("*")):
        if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
            raise ValidationError(f"Refusing to archive a current handoff containing a reparse point: {path}")
        if path.is_file():
            snapshot[path.relative_to(CURRENT).as_posix()] = {"bytes": path.stat().st_size, "sha256": digest(path)}
    generation = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + digest(CURRENT / "handoff_manifest.json")[:12]
    dest = ARCHIVE / generation
    if dest.exists():
        raise ValidationError(f"Current generation archive already exists: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(CURRENT, dest)
    copied = {p.relative_to(dest).as_posix(): {"bytes": p.stat().st_size, "sha256": digest(p)}
              for p in sorted(dest.rglob("*")) if p.is_file()}
    if copied != snapshot:
        shutil.rmtree(dest)
        raise ValidationError("Current-generation archive copy failed hash verification")
    (dest / "preservation_manifest.json").write_text(
        json.dumps({"schema_version": 1, "files": snapshot}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")
    shutil.rmtree(CURRENT)
    return dest


def prepare_current(model: str = "upstage/solar-pro4") -> dict:
    if not REQUEST.is_file():
        raise ValidationError("Fixed request prompt is missing")
    version_result = probe_version(ROOT)
    if version_result.get("status") != "version_observed":
        raise ValidationError("Cannot prepare current without observing local opencode --version")
    archived = archive_current()
    output = prepare_handoff(DEFAULT_RUN, "current", model, version_result["version"], ROOT, mode="report")
    manifest_path = output / "handoff_manifest.json"
    manifest = read_json(manifest_path)
    bundle = read_json(output / "report_bundle.json")
    profile = {
        "schema_version": 1,
        "purpose": "Record preparation-time environment only; it is not evidence about a future writing session.",
        "opencode_version_observed": version_result["version"],
        "requested_model_reference": model,
        "provider_id_observed_for_future_session": None,
        "model_id_observed_for_future_session": None,
        "reasoning_setting_observed_for_future_session": None,
        "context_window_observed_for_future_session": None,
        "output_limit_observed_for_future_session": None,
        "future_session_values_status": "unverified_until_actual_report_session",
        "request_prompt_path": "prompts/REPORT_IN_OPEN_CODE.md",
        "request_prompt_sha256": digest(REQUEST),
        "skill_hashes": {item["path"]: item["sha256"] for item in bundle["instructions"]
                         if item["path"].startswith("skill/synthesis-report/")},
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "model_called": False,
    }
    (output / "runtime_profile.json").write_text(
        json.dumps(profile, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "session_record.template.json").write_text(json.dumps({
        "schema_version": 1, "session_id": None, "harness": "opencode",
        "opencode_version": None, "provider_id": None, "model_id": None,
        "reasoning_level": None, "context_window": None, "output_limit": None,
        "draft_path": None, "draft_sha256": None,
        "evidence_files": [
            {"kind": "session_metadata", "path": None, "sha256": None},
            {"kind": "skill_read_events", "path": None, "sha256": None},
            {"kind": "report_write_event", "path": None, "sha256": None},
        ],
        "skill_reads": [{"path": item["path"], "sha256": item["sha256"]}
                        for item in bundle["instructions"]],
        "report_write_event": None,
        "note": "Fill from the actual OpenCode session export/log. Do not copy preparation-time values as session facts.",
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    review_path = output / "author_review.template.json"
    review = read_json(review_path)
    review["current_authoring_materials"] = {
        name: digest(output / name) for name in
        ("report_facts.json", "report_facts.md", "report_outline.md", "required_figures.json")
    }
    review["required_figure_review"] = [
        {"id": item["id"], "status": "PENDING", "report_heading": item["insertion_heading"],
         "caption": item["caption"], "source_path": item["source_path"],
         "source_sha256": item["source_sha256"]}
        for item in read_json(output / "required_figures.json")["figures"]
    ]
    review_path.write_text(json.dumps(review, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    manifest["request_prompt"] = {"path": "prompts/REPORT_IN_OPEN_CODE.md", "sha256": digest(REQUEST)}
    manifest["artifacts"]["runtime_profile.json"] = digest(output / "runtime_profile.json")
    manifest["artifacts"]["session_record.template.json"] = digest(output / "session_record.template.json")
    manifest["artifacts"]["author_review.template.json"] = digest(review_path)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    selected = select_latest_verified_handoff(DEFAULT_RUN, ROOT)
    return {"status": selected["status"], "path": selected["path"],
            "manifest_sha256": digest(manifest_path), "bundle_sha256": digest(output / "report_bundle.json"),
            "request_prompt_sha256": digest(REQUEST),
            "authoring_materials": manifest.get("authoring_materials"),
            "archived_previous_current": str(archived.relative_to(ROOT).as_posix()) if archived else None,
            "model_called": False}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("verify", help="Validate only fixed current; no fallback")
    prep = sub.add_parser("prepare", help="Archive prior current and regenerate fixed current; no model call")
    prep.add_argument("--model", default="upstage/solar-pro4")
    args = parser.parse_args(argv)
    try:
        result = select_latest_verified_handoff() if args.command == "verify" else prepare_current(args.model)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValidationError, OSError, UnicodeError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
