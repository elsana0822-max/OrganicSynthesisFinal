#!/usr/bin/env python3
"""Synchronize Experiment07 metadata without changing historical experiment files."""
from pathlib import Path
import hashlib
import json

REPO = Path(__file__).resolve().parents[1]
RUN = REPO / "runs" / "celecoxib-20261214-experiment01-askcos-local"
ANALYSIS = RUN / "analysis" / "experiment07"


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


for path in (REPO / "config" / "project.json", RUN / "config.json"):
    config = load(path)
    report = config.setdefault("report", {})
    report.update({"limit_pages": 20, "suggested_pages": "about 15 pages; maximum 20", "body_font_size_pt": 11})
    config.setdefault("optional_analyses", {}).update({
        "episuite": "Experiment07: new MPBPWIN output for 4-methylacetophenone only; other requested reactants unavailable; Experiment06 Celecoxib outputs reused.",
        "mopac": "Experiment02/03 outputs reviewed; no new calculation; O-H-only pKa scope observed.",
        "discovery_studio": "Experiment06 visualizations reused; no new Discovery Studio calculation in Experiment07.",
        "rdkit_accessibility": "Experiment07 isolated-molecule geometry descriptors; no rate or selectivity claim.",
        "harness_comparison": "Common task prepared; no model calls because shared provider, cost, and quota were unverified.",
    })
    save(path, config)

manifest_path = RUN / "manifest.json"
manifest = load(manifest_path)
manifest["experiment07_followup"] = {
    "status": "partial_success",
    "report": "analysis/experiment07/EXPERIMENT07_REPORT.md",
    "results": "analysis/experiment07/experiment07_results.json",
    "status_table": "analysis/experiment07/model_status.csv",
    "manifest": "analysis/experiment07/experiment07_manifest.json",
    "manifest_sha256": sha(ANALYSIS / "experiment07_manifest.json"),
    "summary": "One new MPBPWIN analyte; three unavailable; MOPAC applicability review; RDKit accessibility descriptors; harness comparison not run.",
}
save(manifest_path, manifest)

results_path = RUN / "results.json"
results = load(results_path)
supplementary = results.setdefault("supplementary_analyses", {})
supplementary["experiment07"] = {
    "status": "partial",
    "raw_path": "analysis/experiment07/experiment07_results.json",
    "report_path": "analysis/experiment07/EXPERIMENT07_REPORT.md",
    "evidence_paths": [
        "analysis/experiment07/model_status.csv",
        "analysis/experiment07/experiment07_manifest.json",
        "analysis/experiment07/epi_temperature_property_comparison.csv",
        "analysis/experiment07/raw/episuite/episuite_experiment07_results.json",
        "analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_output.txt",
        "analysis/experiment07/raw/identity/substrate_identities.json",
        "analysis/experiment07/mopac_review/existing_reactant_mopac_values.json",
        "analysis/experiment07/accessibility/approach_accessibility_by_conformer.csv",
        "analysis/experiment07/accessibility/approach_accessibility_summary.csv",
        "analysis/experiment07/accessibility/atom_mapping_and_method.json",
        "analysis/experiment07/accessibility/execution_result.json",
        "analysis/experiment07/harnesses/common_task.md",
        "analysis/experiment07/harnesses/evaluation_rubric.csv",
    ],
    "figure_paths": [
        "analysis/experiment07/figures/approach_accessibility_summary.png",
        "analysis/experiment07/figures/reaction_center_approach_vectors_3d.png",
        "analysis/experiment07/figures/epi_s01_temperature_mp_comparison.png",
        "analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_result_screen.png",
        "analysis/experiment07/figures/4-methylacetophenone_atom_indices.png",
        "analysis/experiment07/figures/ethyl_trifluoroacetate_atom_indices.png",
        "analysis/experiment07/figures/diketone_atom_indices.png",
        "analysis/experiment07/figures/4-sulfamidophenylhydrazine_atom_indices.png",
    ],
    "notes": "Figures are indexed by path and hash in report_bundle.json. The accessibility figures are RDKit/Python, not Discovery Studio results.",
}
save(results_path, results)
print(json.dumps({"status": "synchronized", "experiment07_manifest_sha256": sha(ANALYSIS / "experiment07_manifest.json")}, indent=2))
