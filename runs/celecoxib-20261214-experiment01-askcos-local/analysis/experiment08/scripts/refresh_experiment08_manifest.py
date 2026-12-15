from __future__ import annotations

import hashlib
import json
from pathlib import Path

ANALYSIS = Path(__file__).resolve().parents[1]
RUN = ANALYSIS.parents[1]


TEXT_SUFFIXES = {".txt", ".md", ".csv", ".json", ".log", ".py", ".ps1"}


def canonical_bytes(p: Path) -> bytes:
    raw = p.read_bytes()
    if p.suffix.lower() not in TEXT_SUFFIXES:
        return raw
    return raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")


def sha(p: Path) -> str:
    return hashlib.sha256(canonical_bytes(p)).hexdigest()


manifest_path = ANALYSIS / "experiment08_manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
manifest["hash_policy"] = "Text files are UTF-8; BOM removed and CRLF/CR normalized to LF before size and SHA-256. Binary files use exact bytes."
manifest["files"] = [
    {"path": p.relative_to(RUN).as_posix(), "bytes": len(canonical_bytes(p)), "sha256": sha(p)}
    for p in sorted(ANALYSIS.rglob("*"))
    if p.is_file() and p != manifest_path
]
manifest["non_evidence_captures"] = [
    {"path": "analysis/experiment08/raw/episuite/experiment08_epi_input_state.png", "reason": "Debug capture of a duplicated SMILES entry during UI control testing; not used as a chemical result."},
    {"path": "analysis/experiment08/raw/episuite/experiment08_hydrazine_duplicate_capture.png", "reason": "Duplicate hydrazine result-pane image; the canonical capture is experiment08_sulfamidophenylhydrazine_freebase_epi_screen.png."},
    {"path": "analysis/experiment08/raw/discovery_studio/experiment08_ds_setup_window.png", "reason": "Attempted Discovery Studio launch state only; not a molecule visualization or result."},
]
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

run_manifest_path = RUN / "manifest.json"
run_manifest = json.loads(run_manifest_path.read_text(encoding="utf-8-sig"))
run_manifest["experiment08_followup"]["manifest_sha256"] = sha(manifest_path)
run_manifest_path.write_text(json.dumps(run_manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"manifest_sha256": sha(manifest_path), "files": len(manifest["files"])}, indent=2))
