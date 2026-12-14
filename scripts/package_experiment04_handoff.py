#!/usr/bin/env python3
"""Build a small, curated Experiment04 handoff after checking files for binaries/secrets."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent.parent
RUN = "runs/celecoxib-20261214-experiment01-askcos-local"


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def collect(paths: list[str]) -> list[tuple[Path, str]]:
    items: list[tuple[Path, str]] = []
    for rel in paths:
        src = (WORKSPACE if rel.startswith("handoff/") else ROOT) / rel
        if src.is_file():
            items.append((src, rel.replace("\\", "/")))
        elif src.is_dir():
            items.extend((p, (Path(rel) / p.relative_to(src)).as_posix()) for p in src.rglob("*") if p.is_file())
        else:
            raise FileNotFoundError(src)
    return sorted(set(items), key=lambda pair: pair[1])


def check_files(items: list[tuple[Path, str]]) -> None:
    forbidden_suffixes = {".exe", ".dll", ".zip", ".whl", ".pyd", ".pyc", ".parquet", ".bin", ".safetensors"}
    patterns = [
        re.compile(rb"AIza[0-9A-Za-z_\-]{30,}"),
        re.compile(rb"sk-[A-Za-z0-9]{24,}"),
        re.compile(rb"(?i)(?:GEMINI|GOOGLE|UPSTAGE)_API_KEY\s*[:=]\s*[\"']?(?!your_|<)[A-Za-z0-9_\-]{20,}"),
    ]
    for src, rel in items:
        if src.suffix.lower() in forbidden_suffixes:
            raise ValueError(f"forbidden binary/data artifact: {rel}")
        if src.name.lower() in {".env", "credentials.json"} or any(x in src.name.lower() for x in ("api_key", "token", "secret", "private_key")):
            raise ValueError(f"secret-like file path: {rel}")
        if src.stat().st_size > 30 * 1024 * 1024:
            raise ValueError(f"oversized file: {rel}")
        data = src.read_bytes()
        if any(pattern.search(data) for pattern in patterns):
            raise ValueError(f"potential credential text: {rel}")


def write_zip(output: Path, items: list[tuple[Path, str]]) -> dict:
    if output.exists():
        raise FileExistsError(f"refusing to overwrite {output}")
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=7) as z:
        for src, rel in items:
            z.write(src, rel)
    with zipfile.ZipFile(output) as z:
        bad = z.testzip()
        if bad:
            raise RuntimeError(f"ZIP integrity failure at {bad}")
        entries = z.namelist()
    return {
        "path": str(output.resolve()),
        "bytes": output.stat().st_size,
        "sha256": digest(output),
        "entries": len(entries),
        "testzip": "passed",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=str(WORKSPACE / "handoff"))
    args = parser.parse_args()
    outdir = Path(args.output_dir).resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    include = [
        f"{RUN}/analysis/experiment04",
        f"{RUN}/analysis/experiment03/EXPERIMENT03_REPORT.md",
        f"{RUN}/analysis/experiment03/MOPAC_OPTIMIZER_NOTES.md",
        f"{RUN}/analysis/experiment03/figure_inventory.json",
        f"{RUN}/analysis/experiment03/mopac_best_results.json",
        f"{RUN}/analysis/experiment03/mopac_retry_comparison.csv",
        f"{RUN}/analysis/experiment02/EXPERIMENT02_REPORT.md",
        f"{RUN}/analysis/experiment02/yield_model_assessment.json",
        f"{RUN}/analysis/experiment02/condition_candidates_comparison.csv",
        f"{RUN}/raw/aizynthfinder/route_analysis.md",
        f"{RUN}/raw/aizynthfinder/route_reactions.json",
        "README.md",
        "SCHOOL_START.md",
        "AGENTS.md",
        "config/project.json",
        "config/model_sources.json",
        "docs/STATUS.md",
        "docs/MODEL_CONNECTIONS.md",
        "skill/synthesis-report",
        "school_handoff/README.md",
        "school_handoff/EXPERIMENT04_STATUS.md",
        "school_handoff/SCHOOL_START_PROMPT_KO.txt",
        "school_handoff/YIELD_CHECKPOINT_CHECKLIST.md",
        "scripts/validate_experiment02.py",
        "scripts/validate_experiment03.py",
        "scripts/validate_experiment04.py",
        "scripts/prepare_solar_pro4_request.py",
        "scripts/package_experiment04_handoff.py",
        "handoff/github_sync_experiment04.json",
    ]
    items = collect(include)
    check_files(items)
    result = write_zip(outdir / "OrganicSynthesis_Experiment04_Handoff.zip", items)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
