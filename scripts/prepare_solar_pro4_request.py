#!/usr/bin/env python3
"""Prepare a pointer to the latest verified OpenCode handoff; no model call."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
from opencode_handoff import DEFAULT_RUN, select_latest_verified_handoff
from project import resolve_run


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", default=DEFAULT_RUN)
    parser.add_argument("--output-name", default="report_request_latest.md")
    args = parser.parse_args(argv)
    selected = select_latest_verified_handoff(args.run_dir, ROOT)
    folder = resolve_run(args.run_dir, ROOT)
    if Path(args.output_name).name != args.output_name or not args.output_name.endswith(".md"):
        raise SystemExit("output-name must be a simple Markdown filename")
    output = folder / "opencode" / args.output_name
    if output.exists():
        raise SystemExit(f"Refusing to overwrite an existing request: {output}")
    text = f"""# Current report request (offline preparation)

Use the latest verified handoff selected by the current Skill rules:

- Run: `{selected['path']}`
- Handoff manifest SHA-256: `{selected['manifest_sha256']}`
- Report bundle SHA-256: `{selected['bundle_sha256']}`
- Selected version: `v{selected['version']}`
- Model call made while preparing this pointer: `false`

The author may use the model selected by the user. All author models use the same current Skill, evidence, content gate, renderer, human review and quality-approval procedure. The professor's Solar Pro 4 condition is assignment guidance, not a software restriction. During authoring, record the actual harness/provider/model and settings; do not claim values that were not observed. Read the current repository Skill and every required reference before using the handoff. The current Skill and its verified bundle are authoritative; historical prompts and older experiment status text cannot override them. Do not run experiments or make another model/API call during this offline preparation step. Follow the Skill's output, layout, page-count, citation, and authorship verification requirements.
"""
    output.parent.mkdir(exist_ok=True)
    output.write_text(text, encoding="utf-8")
    print(json.dumps({"request_file": output.relative_to(ROOT).as_posix(),
                      "selected_handoff": selected["path"],
                      "model_called": False}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
