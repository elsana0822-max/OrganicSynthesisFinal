#!/usr/bin/env python3
"""Check Experiment02 evidence links and critical scientific-status fields."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import rdMolDescriptors

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "runs" / "celecoxib-20261214-experiment01-askcos-local"
EXP = RUN / "analysis" / "experiment02"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    checks = {}
    manifest = load(RUN / "manifest.json")
    origin = load(RUN / "run_origin.json")
    parent = ROOT / "runs" / origin["parent_run"]
    checks["run_identity_consistent"] = manifest["run_id"] == RUN.name == origin["run_id"]
    checks["parent_result_hash_preserved"] = sha256(parent / "results.json") == origin["parent_results_sha256"]
    bundle = load(RUN / "report_bundle.json")
    checks["bundle_id_matches_follow_on"] = bundle["run_id"] == RUN.name
    checks["bundle_coverage_complete"] = bool(bundle.get("report_coverage", {}).get("complete"))
    bundle_note = bundle.get("note", "")
    coverage_note = bundle.get("report_coverage", {}).get("note", "")
    checks["bundle_note_is_record_coverage_only"] = (
        "not chemical validity" in bundle_note or "not chemical validation" in bundle_note
    ) and "recording check" in coverage_note

    target = load(RUN / "target.json")
    mol = Chem.MolFromSmiles(target["smiles"])
    checks["target_rdkit_identity"] = bool(mol and rdMolDescriptors.CalcMolFormula(mol) == "C17H14F3N3O2S" and Chem.MolToInchiKey(mol) == "RZEKVGVHFLEQIL-UHFFFAOYSA-N")
    cl = Chem.MolFromSmiles("Cl")
    checks["chlorine_token_rdkit_parses_as_hcl"] = bool(cl and rdMolDescriptors.CalcMolFormula(cl) == "HCl" and cl.GetAtomWithIdx(0).GetNumImplicitHs() == 1)

    mopac = load(EXP / "mopac" / "parsed" / "mopac_results.json")
    mrows = mopac["results"]
    checks["six_mopac_structures"] = len(mrows) == 6
    checks["six_scf_outputs_and_atom_maps"] = all(r["scf_converged"] and r["job_ended_normally"] and r["arc_atom_order_matches_input_sdf"] for r in mrows)
    checks["gnorm_misses_remain_explicit"] = all(not r["gnorm_target_met"] for r in mrows)
    checks["all_mopac_records_exclude_bz"] = all(not r["mopac_bz_used"] for r in mrows)
    checks["charges_cover_all_atoms"] = sum(1 for _ in csv.DictReader((EXP / "mopac" / "parsed" / "mopac_atomic_charges.csv").open(encoding="utf-8-sig"))) == sum(int(r["atom_count_including_hydrogens"]) for r in load(EXP / "mopac" / "preparation_v4" / "preparation_manifest.json")["target_and_route_components"])

    yield_review = load(EXP / "yield_model_assessment.json")
    checks["ai_yield_values_remain_null"] = all(v is None for section in ("rxn_yields", "drfp") for v in yield_review[section]["accepted_yield_percent"].values())
    checks["literature_yield_values_separate"] = yield_review["literature_yields_percent_not_ai"] == {"AIZ-R01-S01": 100, "AIZ-R01-S02": 90}

    required_files = [
        EXP / "EXPERIMENT02_REPORT.md", EXP / "condition_candidates_comparison.csv",
        EXP / "experiment02_model_status.csv", EXP / "askcos_literature_temperature_comparison.png",
        EXP / "mopac_descriptors_and_convergence.png", EXP / "celecoxib_pm6_cosmo_final_geometry_preview.png",
        EXP / "structure_validation.json", EXP / "chlorine_smiles_semantics.json",
        EXP / "mopac" / "security_review.json", EXP / "mopac" / "calculations" / "attempts_index.json",
        ROOT / "scripts" / "prepare_experiment02_mopac.py", ROOT / "scripts" / "parse_experiment02_mopac.py",
        ROOT / "scripts" / "run_experiment02_mopac.ps1",
    ]
    checks["required_analysis_files_present"] = all(path.exists() and path.stat().st_size > 0 for path in required_files)
    checks["mopac_security_hashes_match_live_executable"] = (
        sha256(Path(r"C:\OrganicSynthesisWorkspace\tools\mopac-23.2.6\mopac-23.2.6-win\bin\mopac.exe"))
        == load(EXP / "mopac" / "security_review.json")["verified_mopac_exe_sha256"]
    )

    result = {"checks": checks, "all_checks_pass": all(checks.values()), "checked_on_local_date": "2026-12-14"}
    (EXP / "validation.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
