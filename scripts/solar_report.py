#!/usr/bin/env python3
"""Deprecated compatibility entry point; model-specific API report generation is disabled.

All authors use the model-neutral Skill and the official staging renderer/finalizer.
This module performs no network access and never writes a report.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

MESSAGE = (
    "BLOCKED: this legacy model-specific report/API path is retired. "
    "Use the model-neutral Skill, write under report/staging/<session-id>/, "
    "then run scripts/finalize_report.py render-draft and approve-render."
)


def run(*_args, **_kwargs):
    raise RuntimeError(MESSAGE)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, help="Accepted only for backward-compatible error guidance")
    # Accept retired flags only as unknown arguments so old invocations fail
    # with the single migration message without retaining a model/API option.
    parser.parse_known_args(argv)
    print(MESSAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
