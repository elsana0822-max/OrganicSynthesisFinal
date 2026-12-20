"""Authoring entry gate; no model calls, experiment reruns, or report generation."""
from __future__ import annotations

import hashlib
import importlib
import json
import re
import subprocess
import sys
from pathlib import Path

from project import ROOT, ValidationError, read_json
from current_report_handoff import ensure_current
from report_fact_contract import render_cards
from report_evidence_tables import exhibits

ORIGIN = "https://github.com/elsana0822-max/OrganicSynthesisFinal"
RUN = "runs/celecoxib-20261214-experiment01-askcos-local"
CURRENT = RUN + "/opencode/current"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def restore_recorded_newlines(root: Path) -> list[str]:
    """Recover exact recorded source bytes in this disposable clone, only
    when changing LF/CRLF alone matches the existing original SHA and size.
    Do not edit tracked hash records, instructions, figure bytes or values.
    Validate every candidate before writing any of them.
    """
    current = root / CURRENT
    manifest = read_json(current / "handoff_manifest.json")
    facts_path = current / "report_facts.json"
    if digest(facts_path.read_bytes()) != manifest["artifacts"]["report_facts.json"]:
        raise ValidationError("Current facts artifact hash mismatch; no newline recovery")
    records = {}
    for row in [*manifest["source_files"], *read_json(facts_path)["source_records"].values()]:
        rel = row["path"]
        if not rel.startswith(RUN + "/"):
            continue  # Writing instructions may legitimately have changed.
        if rel in records and records[rel] != (row["sha256"], row["bytes"]):
            raise ValidationError("Conflicting source checksum: " + rel)
        records[rel] = (row["sha256"], row["bytes"])
    changes = []
    for rel, (expected, size) in records.items():
        path = root / rel
        if not path.resolve().is_relative_to((root / RUN).resolve()) or path.is_symlink():
            raise ValidationError("Unsafe source path: " + rel)
        raw = path.read_bytes()
        if (digest(raw), len(raw)) == (expected, size):
            continue
        if path.suffix.lower() not in {".json", ".csv", ".md", ".txt", ".log"}:
            raise ValidationError("Non-text source hash mismatch: " + rel)
        try:
            raw.decode("utf-8-sig")
        except UnicodeError as exc:
            raise ValidationError("Non-UTF8 source hash mismatch: " + rel) from exc
        lf = raw.replace(b"\r\n", b"\n")
        candidate = next((b for b in (lf, lf.replace(b"\n", b"\r\n"))
                          if (digest(b),len(b)) == (expected,size)), None)
        if candidate is None:
            raise ValidationError("Source content/hash mismatch (not LF/CRLF): " + rel)
        changes.append((path, candidate))
    for path, data in changes:
        path.write_bytes(data)
    return [path.relative_to(root).as_posix() for path,_ in changes]


def check_checkout(root: Path) -> str:
    def git(*args):
        try:
            return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True,
                                  encoding="utf-8", errors="replace", timeout=60).stdout.strip()
        except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
            raise ValidationError(f"git {' '.join(args)} failed: {exc}; {getattr(exc, 'stderr', '') or ''}") from exc
    if Path(git("rev-parse", "--show-toplevel")).resolve() != root.resolve():
        raise ValidationError("Run from the actual cloned OrganicSynthesisFinal repository")
    if git("remote", "get-url", "origin").rstrip("/").removesuffix(".git") != ORIGIN:
        raise ValidationError("origin must be the official OrganicSynthesisFinal GitHub repository")
    head = git("rev-parse", "HEAD")
    remote = git("ls-remote", "origin", "refs/heads/main").split()
    if not re.fullmatch(r"[0-9a-f]{40}", head) or remote != [head, "refs/heads/main"]:
        raise ValidationError("Local HEAD differs from remote main: obtain a fresh clone")
    return head

def prepare_authoring(root: Path = ROOT) -> dict:
    head = check_checkout(root)
    for module in ("docx", "PIL"):
        try:
            importlib.import_module(module)
        except ImportError as exc:
            raise ValidationError("Report packages missing: python -m pip install python-docx Pillow PyMuPDF") from exc
    recovered = restore_recorded_newlines(root)
    selected = ensure_current()
    if selected.get("status") != "selected_current_verified":
        raise ValidationError("Current report evidence is not verified")
    current = root / selected["path"]
    if current.resolve() != (root / CURRENT).resolve():
        raise ValidationError("Unexpected current report handoff")
    facts = read_json(current / "report_facts.json")
    cards = render_cards(facts, root)
    _, tables, _ = exhibits(facts, root)
    manifest = read_json(current / "required_figures.json")
    if (len(cards["cards"]) != 21 or len(tables) != 14
            or manifest.get("required_count") != 10 or len(manifest["figures"]) != 10):
        raise ValidationError("Mandatory report assets are incomplete")
    from report_budget import plan
    return {"budget_plan": plan(), "status": "READY_TO_AUTHOR_NOT_FINAL_REPORT", "checkout_dir": str(root.resolve()),
            "head_sha": head, "current_path": selected["path"], "bundle_sha256": selected["bundle_sha256"],
            "data_tables": len(tables), "required_figures": 10, "source_fact_cards": len(cards["cards"]),
            "cards": cards["cards"], "restored_original_newline_paths": recovered, "model_called": False}

def main() -> int:
    try:
        print(json.dumps(prepare_authoring(), ensure_ascii=False, indent=2))
        return 0
    except (ValidationError, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
