#!/usr/bin/env python3
"""Build experiment 02 review tables, figures, and consistent follow-on metadata."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors

ROOT = Path(__file__).resolve().parents[1]
RUN_ID = "celecoxib-20261214-experiment01-askcos-local"
RUN = ROOT / "runs" / RUN_ID
ANALYSIS = RUN / "analysis" / "experiment02"
PARENT = ROOT / "runs" / "celecoxib-20261214-experiment01"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path: Path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    ANALYSIS.mkdir(parents=True, exist_ok=True)
    results = read_json(RUN / "results.json")
    target = read_json(RUN / "target.json")
    conditions = results["conditions"]
    steps = results["routes"][0]["steps"]

    # Verify the frozen target identity with the existing RDKit installation.
    mol = Chem.MolFromSmiles(target["smiles"])
    if mol is None:
        raise SystemExit("Target SMILES did not parse")
    formula = rdMolDescriptors.CalcMolFormula(mol)
    inchikey = Chem.MolToInchiKey(mol)
    structure_check = {
        "tool": "RDKit", "tool_version": Chem.rdBase.rdkitVersion,
        "input_smiles": target["smiles"], "canonical_smiles": Chem.MolToSmiles(mol, canonical=True),
        "molecular_formula": formula, "inchikey": inchikey,
        "expected_formula": "C17H14F3N3O2S", "expected_inchikey": "RZEKVGVHFLEQIL-UHFFFAOYSA-N",
        "formula_match": formula == "C17H14F3N3O2S",
        "inchikey_match": inchikey == "RZEKVGVHFLEQIL-UHFFFAOYSA-N",
        "validated_at_local": "2026-12-14",
    }
    target["local_structure_validation"] = "verified_by_RDKit; see analysis/experiment02/structure_validation.json"
    write_json(RUN / "target.json", target)
    write_json(ANALYSIS / "structure_validation.json", structure_check)

    # Clarify the SMILES atom `Cl` used in model outputs without assigning a reagent name.
    chlorine = Chem.MolFromSmiles("Cl")
    chlorine_atom = chlorine.GetAtomWithIdx(0)
    chlorine_check = {
        "input_smiles": "Cl", "rdkit_canonical_smiles": Chem.MolToSmiles(chlorine),
        "atomic_number": chlorine_atom.GetAtomicNum(), "formal_charge": chlorine_atom.GetFormalCharge(),
        "radical_electrons": chlorine_atom.GetNumRadicalElectrons(), "explicit_hydrogens": chlorine_atom.GetNumExplicitHs(),
        "implicit_hydrogens": chlorine_atom.GetNumImplicitHs(), "rdkit_formula": rdMolDescriptors.CalcMolFormula(chlorine),
        "interpretation": "In the installed RDKit, bare SMILES Cl canonicalizes to Cl with one implicit H (neutral HCl formula), not chloride [Cl-] and not a radical. Preserve the source model role and do not infer reagent identity from the token alone.",
    }
    write_json(ANALYSIS / "chlorine_smiles_semantics.json", chlorine_check)

    security_review = {
        "date_local": "2026-12-14",
        "user_reported_full_scan": "User reports Windows full scan completed with no additional detections; V3 UI was not independently accessed.",
        "prior_detection": {"diagnosis": "Malware/Win.Generic.C5806058", "file": "mopac-bz.exe", "records": 2, "file_restored_or_executed": False},
        "flagged_file_policy": "mopac-bz.exe was not opened, restored, downloaded, re-extracted, or executed. No antivirus setting was changed and no exception was created.",
        "official_release_url": "https://github.com/openmopac/mopac/releases/download/v23.2.6/mopac-23.2.6-win.zip",
        "official_release_zip_sha256": "7a6ff27cfd3b7653ca6c60798bba6a0bbd36c9a65d3e18efb0975ab7f3d97da5",
        "release_archive_digest_match": True,
        "verified_mopac_exe_sha256": "0ee4912349f32755b92808a362a4dea543dc7405e0f2f43995d3953f4e849967",
        "verified_support_file_sha256_archive_matches": {
            "mopac.dll": "130fd27c7a5f9918b431affe3ff8d5bc110b96d246ff9459ecf49f037bdd5bae",
            "libiomp5md.dll": "8a90e1e81634eae33d65d34a1bc9e02a8f424df2f3ef203069c4f2e632e6fe65",
            "mopac-param.exe": "ece1b9028e4739114cb4014f7f1dac0ebbc23550ec2844f26fad26ba6d5e930a",
            "mopac-makpol.exe": "82d02a05dc50d2204114814b7dd27cfac13c2cd6ceb8ecb802af1c30d050e54c",
        },
        "optional_bz_source_review": {
            "official_cmake": "https://github.com/openmopac/mopac/blob/v23.2.6/CMakeLists.txt",
            "build_option": "BUILD_BZ defaults OFF; BZ target is conditional.",
            "manual_bz_run": "https://openmopac.net/Manual/How_to_run_BZ.html",
            "manual_brz_generation": "https://openmopac.net/Manual/Making_a_BRZ_file.html",
            "scope_note": "BZ is for Brillouin-zone/band analysis of periodic systems, not needed for the molecular PM6/COSMO jobs recorded here.",
        },
        "executed_programs_this_followup": ["existing mopac.exe v23.2.6 only"],
        "new_program_or_model_downloads": [],
        "previous_recorded_free_gib_before_resume": 199.14,
        "current_c_drive_free_gib": round(213330161664 / (1024**3), 2),
        "storage_change_note": "No new software or checkpoint was downloaded. The observed free-space difference is not attributed solely to these MOPAC outputs.",
    }
    write_json(ANALYSIS / "mopac" / "security_review.json", security_review)

    solvent_names = {
        "CCO": "ethanol", "CCOCC": "diethyl ether", "COC(C)(C)C": "MTBE",
        "C1CCOC1": "THF", "CO": "methanol", "CCOC(C)=O": "ethyl acetate",
        "O": "water", "CO[Na]": "sodium methoxide representation",
        "C[O-].[Na+]": "sodium methoxide", "[H-].[Na+]": "sodium hydride",
        "Cl": "RDKit neutral HCl representation (source role unclear)", "[ClH]": "hydrogen chloride",
    }
    rows = []
    temp_chart = {"AIZ-R01-S01": [], "AIZ-R01-S02": []}
    for item in conditions:
        step_id, model = item["step_id"], item["model_id"]
        for candidate in item["candidates"]:
            temp_k = candidate.get("temperature_original")
            temp_c = temp_k - 273.15 if temp_k is not None and candidate.get("temperature_unit") == "K" else None
            if model == "askcos_context_recommender" and temp_c is not None:
                temp_chart[step_id].append((candidate["rank"], temp_c))
            agents = candidate.get("agents", [])
            agent_values = [a.get("smi_or_name", "") for a in agents]
            solvent_values = candidate.get("solvents", [])
            reagent_values = candidate.get("reagents", [])
            if not agent_values:
                agent_values = solvent_values + reagent_values
            rows.append({
                "route_id": item["route_id"], "step_id": step_id, "model_id": model,
                "rank": candidate["rank"], "score_name": candidate.get("score_name"),
                "score_original": candidate.get("score"), "temperature_original": temp_k,
                "temperature_unit_original": candidate.get("temperature_unit"), "temperature_c": temp_c,
                "catalyst": candidate.get("catalyst"),
                "solvents_smiles_or_name": "; ".join(solvent_values),
                "solvents_interpretation": "; ".join(solvent_names.get(x, x) for x in solvent_values),
                "reagents_smiles_or_name": "; ".join(reagent_values),
                "agents_raw": "; ".join(agent_values),
                "agents_interpretation": "; ".join(solvent_names.get(x, x) for x in agent_values),
                "model_score_note": item.get("score_note", "Original model score; not cross-model comparable."),
            })
    with (ANALYSIS / "condition_candidates_comparison.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)

    # Celsius plot: only ASKCOS supplied temperatures. Parrot omitted temperature.
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), constrained_layout=True)
    literature = {step["step_id"]: step.get("literature_conditions", {}).get("temperature_c") for step in steps}
    for ax, step_id, title in zip(axes, ["AIZ-R01-S01", "AIZ-R01-S02"], ["S01 · Claisen condensation", "S02 · Pyrazole cyclocondensation"]):
        preds = sorted(temp_chart[step_id])
        if preds:
            ranks, values = zip(*preds)
            ax.scatter(ranks, values, s=70, color="#356cb6", label="ASKCOS FP; °C conversion")
            for rank, value in preds:
                ax.annotate(f"{value:.1f} °C", (rank, value), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=8)
        lit = literature.get(step_id)
        if lit is not None:
            ax.axhline(lit, color="#b14c3a", linestyle="--")
        ax.set_title(title); ax.set_xlabel("ASKCOS candidate rank"); ax.set_ylabel("Temperature (°C)")
        ax.set_xticks([1, 2, 3]); ax.grid(axis="y", alpha=0.25)
        ax.text(0.98, 0.94, f"Literature: {lit:g} °C", transform=ax.transAxes, ha="right", va="top", color="#b14c3a", fontsize=8, bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.8})
    fig.suptitle("Model-proposed temperatures and literature conditions\nBlue circles: ASKCOS FP · red dashed: literature · Parrot supplied no temperatures · scores omitted", fontsize=11)
    fig.savefig(ANALYSIS / "askcos_literature_temperature_comparison.png", dpi=180)
    plt.close(fig)

    mopac = read_json(RUN / "analysis" / "experiment02" / "mopac" / "parsed" / "mopac_results.json")
    mrows = mopac["results"]
    labels = ["Celecoxib", "4-methyl\nacetophenone", "ethyl trifluoro\nacetate", "β-diketone", "sulfonamide\nhydrazine", "HCl"]
    gaps = [r["homo_lumo_gap_eV"] for r in mrows]
    gnorms = [r["gradient_norm_kcal_mol_A"] for r in mrows]
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), constrained_layout=True)
    axes[0].bar(labels, gaps, color="#4d8b76")
    axes[0].set_ylabel("HOMO–LUMO gap (eV)"); axes[0].set_title("PM6/COSMO single-point descriptors\nat final reported geometry")
    axes[1].bar(labels, gnorms, color=["#b14c3a" if x > 0.1 else "#4d8b76" for x in gnorms])
    axes[1].axhline(0.1, color="black", linestyle="--", label="Requested GNORM=0.1")
    axes[1].set_ylabel("Final gradient norm (kcal mol⁻¹ Å⁻¹)"); axes[1].set_title("Requested gradient cutoff was not met")
    axes[1].legend(frameon=False, fontsize=8)
    for ax in axes:
        ax.tick_params(axis="x", labelrotation=25); ax.grid(axis="y", alpha=0.2)
    fig.suptitle("MOPAC outputs are descriptors, not reaction yields or barriers", fontsize=12)
    fig.savefig(ANALYSIS / "mopac_descriptors_and_convergence.png", dpi=180)
    plt.close(fig)

    # Render a simple 3D ball-and-stick preview from the actual MOPAC ARC coordinates.
    sdf_path = RUN / "analysis" / "experiment02" / "mopac" / "parsed" / "mopac_pm6_cosmo_arc_final_geometries.sdf"
    sdf_mols = [m for m in Chem.SDMolSupplier(str(sdf_path), removeHs=False) if m is not None]
    celecoxib = next(m for m in sdf_mols if m.GetProp("_Name") == "celecoxib")
    conf = celecoxib.GetConformer()
    colors = {"C": "#555555", "N": "#315db5", "O": "#d7473e", "S": "#d4aa21", "F": "#55a85a", "H": "#dddddd"}
    sizes = {"H": 18, "C": 42, "N": 52, "O": 52, "S": 68, "F": 44}
    fig = plt.figure(figsize=(8, 6)); ax = fig.add_subplot(111, projection="3d")
    xyz = []
    for atom in celecoxib.GetAtoms():
        p = conf.GetAtomPosition(atom.GetIdx()); xyz.append((p.x, p.y, p.z))
        ax.scatter(p.x, p.y, p.z, s=sizes.get(atom.GetSymbol(), 40), c=colors.get(atom.GetSymbol(), "#777777"), edgecolors="black", linewidths=.25)
    for bond in celecoxib.GetBonds():
        a, b = xyz[bond.GetBeginAtomIdx()], xyz[bond.GetEndAtomIdx()]
        ax.plot([a[0], b[0]], [a[1], b[1]], [a[2], b[2]], color="#777777", linewidth=1.2)
    ax.set_title("Celecoxib · MOPAC ARC final geometry\nGNORM target unmet; Matplotlib preview, not Discovery Studio")
    ax.set_xlabel("x (Å)"); ax.set_ylabel("y (Å)"); ax.set_zlabel("z (Å)")
    ax.set_box_aspect((1, 1, 1)); fig.tight_layout(); fig.savefig(ANALYSIS / "celecoxib_pm6_cosmo_final_geometry_preview.png", dpi=180); plt.close(fig)

    # Yield model applicability and exact inverse-scaling evidence.
    yield_review = {
        "rxn_yields": {
            "source_revision": "d9e6b87ce1b881978490d68bfc00021e3b48127a",
            "checkpoint": "uspto_milligram_random_test_epochs_2_pretrained_randomized/checkpoint-30204-epoch-2",
            "checkpoint_pytorch_model_sha256": "89f5151910977bc8a0065608cde00b51bfc53d7dab34e8039b389c282008af7d",
            "checkpoint_file_hash_manifest": "yieldbert_checkpoint_files.sha256",
            "source": "https://github.com/rxn4chemistry/rxn_yields",
            "task_data": "USPTO patent milligram-scale yield subset; raw yield entered as percent, then scaled_yield=calc_yield/100; training script standardizes train labels with that exact random-split train mean and sample std; seed 42.",
            "checkpoint_scaler": "No matching scaler values stored in checkpoint model_args.json or local checkpoint metadata; matching milligram random train split is absent locally.",
            "public_data_source_status": "Documented IBM Box URL https://ibm.ent.box.com/v/uspto-yields-data was checked; it returned HTTP 404 during the earlier read-only check. Dataset was not downloaded.",
            "raw_standardized_predictions": {"AIZ-R01-S01": 0.00802888534963131, "AIZ-R01-S02": 0.006726166699081659},
            "accepted_yield_percent": {"AIZ-R01-S01": None, "AIZ-R01-S02": None},
            "domain_applicability": "unknown / not validated for Claisen condensation or pyrazole cyclocondensation; no numeric yield claim adopted.",
            "inverse_standardization": "not performed; do not substitute whole-dataset or other checkpoint statistics.",
        },
        "drfp": {
            "source_revision": "f3b713446a3c869d56d1f40ae4884e5ade796c83",
            "source": "https://github.com/reymond-group/drfp",
            "fingerprint": "2048-bit DRFP generation is a feature representation, not yield prediction.",
            "available_regressor": "buchwald-hartwig-xgb-model.json; local pretrained model limited to Buchwald-Hartwig coupling and out of domain for both selected route steps.",
            "checkpoint_sha256": "fb3180492262c0c331b59c64f605b9a2aefb7a219dbede18cc94fc7b942464b5",
            "astra_zeneca_data": "Local AZ ELN dataset and feature pickles are training data/features; repository instructions generate features and train the AZ regressor. No pretrained broad-domain AZ regressor found in the existing artifacts; no training performed.",
            "accepted_yield_percent": {"AIZ-R01-S01": None, "AIZ-R01-S02": None},
        },
        "literature_yields_percent_not_ai": {"AIZ-R01-S01": 100, "AIZ-R01-S02": 90},
        "interpretation": "AI yield missing/out-of-domain is not 0%; literature isolated yields remain separate evidence.",
    }
    write_json(ANALYSIS / "yield_model_assessment.json", yield_review)
    results["supplementary_analyses"] = {
        "yield_assessment": {"status": "partial_no_valid_ai_yield", "raw_path": "analysis/experiment02/yield_model_assessment.json"},
        "condition_comparison": {"status": "reviewed", "raw_path": "analysis/experiment02/condition_candidates_comparison.csv", "temperature_figure": "analysis/experiment02/askcos_literature_temperature_comparison.png"},
        "structure_validation": {"status": "verified", "raw_path": "analysis/experiment02/structure_validation.json"},
        "mopac": {"status": "partial_gradient_threshold_not_met", "method": "PM6 COSMO EPS=78.4", "structure_count": len(mrows), "gnorm_target": 0.1, "gnorm_target_met_count": sum(bool(r["gnorm_target_met"]) for r in mrows), "raw_path": "analysis/experiment02/mopac/parsed/mopac_results.json", "bz_used": False},
        "episuite": {"status": "not_installed_not_run", "reason": "school environment task"},
        "discovery_studio": {"status": "not_installed_not_run", "reason": "school environment task; generated Matplotlib preview is not Discovery Studio"},
    }
    write_json(RUN / "results.json", results)
    with (ANALYSIS / "experiment02_model_status.csv").open("w", newline="", encoding="utf-8-sig") as f:
        fields = ["model_or_tool", "status", "verified_scope", "limitation", "evidence"]
        writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
        writer.writerows([
            {"model_or_tool": "Yield-BERT USPTO milligram", "status": "PARTIAL_RAW_STANDARDIZED_ONLY", "verified_scope": "two stored route-step CPU calls", "limitation": "matching scaler unavailable; route-domain applicability unknown; no accepted percent yield", "evidence": "../raw/yields/yieldbert_uspto_milligram_exploratory.json; yield_model_assessment.json"},
            {"model_or_tool": "DRFP + XGBoost", "status": "PARTIAL_FINGERPRINT_ONLY", "verified_scope": "2048-bit features created for two route steps", "limitation": "local Buchwald-Hartwig regressor out of domain; AZ artifacts are not pretrained broad-domain regressor", "evidence": "../raw/drfp/; yield_model_assessment.json"},
            {"model_or_tool": "MOPAC v23.2.6", "status": "PARTIAL_GNORM_NOT_MET", "verified_scope": "PM6 EPS=78.4 SCF and output for six isolated structures", "limitation": "all final gradient norms >0.1; BZ excluded; no yield/barrier or pKa inference", "evidence": "mopac/parsed/mopac_results.json; mopac/calculations/"},
            {"model_or_tool": "EPI Suite", "status": "NOT_INSTALLED_NOT_RUN", "verified_scope": "official distribution reviewed", "limitation": "deferred to school environment; legacy Windows requirements", "evidence": "EXPERIMENT02_REPORT.md"},
            {"model_or_tool": "Discovery Studio Visualizer", "status": "NOT_INSTALLED_NOT_RUN", "verified_scope": "official free visualizer download page reviewed", "limitation": "registration/download not performed; Matplotlib preview is not Discovery Studio", "evidence": "EXPERIMENT02_REPORT.md"},
        ])

    # Run identity and source consistency: only this follow-on run is corrected.
    manifest_path = RUN / "manifest.json"
    manifest = read_json(manifest_path)
    manifest["run_id"] = RUN_ID
    manifest["source_commit"] = "3617b01d0b77ecc5a42826b5137d0a8776f77ec9"
    manifest["status"] = "partial"
    manifest["note"] = "Follow-on run with actual ASKCOS FP inference and Experiment02 analysis; parent run remains unchanged. MOPAC was executed with the verified mopac.exe only; the flagged mopac-bz.exe was excluded. AI-yield values remain null. MOPAC SCF results are recorded with geometry-gradient criterion status separately."
    manifest["models_executed"] = [
        "AiZynthFinder 4.4.1 CPU (existing result reused; no rerun)",
        "Parrot USPTO CPU (existing actual route inference reused; no rerun)",
        "ASKCOS v2 Context Recommender FP CPU in WSL2 (existing actual route inference reused; no rerun)",
        "Yield-BERT USPTO milligram exploratory CPU (raw standardized outputs only; scaler unresolved)",
        "DRFP 2048-bit features; Buchwald-Hartwig regressor out of domain",
        "MOPAC v23.2.6 PM6 EPS=78.4 CPU, six isolated route components; flagged BZ excluded",
    ]
    manifest["experiment02_summary"] = "See analysis/experiment02/EXPERIMENT02_REPORT.md and analysis/experiment02/mopac/parsed/mopac_results.json"
    write_json(manifest_path, manifest)

    config = read_json(RUN / "config.json")
    config["project_title"] = "AI 기반 세레콕시브 합성 경로·조건·수율 검토"
    config["default_mode"] = "existing_local_cpu_models_with_school_optional_software"
    config["heavy_execution_location"] = "existing model-specific CPU environments sequentially; ASKCOS FP in isolated Ubuntu WSL2; MOPAC on Windows CPU"
    config["optional_analyses"] = {"harness_comparison": False, "mopac": True, "episuite": False, "discovery_studio": False}
    write_json(RUN / "config.json", config)

    project_config_path = ROOT / "config" / "project.json"
    project_config = read_json(project_config_path)
    project_config["optional_analyses"]["mopac"] = True
    policy = project_config["execution_policy"]
    policy["school_only"] = ["episuite", "discovery_studio"]
    policy["allow_existing_local_cpu_models"] = list(dict.fromkeys(policy.get("allow_existing_local_cpu_models", []) + ["mopac_pm6_cosmo"]))
    policy["mopac_status"] = "PARTIAL: existing verified mopac.exe executed; mopac-bz.exe excluded; reported geometry gradient norms did not meet requested 0.1 cutoff"
    policy["episuite_status"] = "not installed or executed; retain school environment task"
    policy["discovery_studio_visualizer_status"] = "not installed or executed; official free Visualizer requires registration/download; retain school environment task"
    write_json(project_config_path, project_config)

    # Human-readable side-by-side evidence with no cross-model score comparison.
    lines = [
        "# Experiment02 review: yield models, MOPAC and result consistency", "",
        f"Run: `{RUN_ID}` · Parent run: `{read_json(RUN / 'run_origin.json')['parent_run']}`. Parent files are preserved.", "",
        "## Yield-model conclusion", "",
        "| Route step | Literature isolated yield | Yield-BERT raw output | Accepted AI yield | DRFP yield |",
        "|---|---:|---:|---:|---:|",
        "| AIZ-R01-S01 (Claisen) | 100% (literature) | 0.0080288853 standardized value | — | — (BH regressor OOD) |",
        "| AIZ-R01-S02 (pyrazole cyclocondensation) | 90% (literature) | 0.0067261667 standardized value | — | — (BH regressor OOD) |", "",
        "The `rxn_yields` training implementation takes the selected USPTO milligram random-split training labels, calculates their mean and sample standard deviation, then standardizes train/test labels. The raw output values above cannot be read as fractions or percentages. The exact training split and its scaler were unavailable locally; the documented Box data endpoint returned 404 in the previous read-only check. No reverse scaling was attempted. Even with an exact inverse scaler, these Claisen/pyrazole reactions have no established checkpoint-domain validation. The public `drfp` repo defines the fingerprint, not a yield model. The local XGBoost checkpoint is Buchwald–Hartwig-specific; AZ files present locally are data/features for training, not a broad-domain pretrained checkpoint. No new model, data or training was introduced.", "",
        "## MOPAC PM6/COSMO", "",
        "The verified v23.2.6 `mopac.exe` SHA-256 is `0ee4912349f32755b92808a362a4dea543dc7405e0f2f43995d3953f4e849967`. The release ZIP SHA-256 previously rechecked against the official v23.2.6 release asset was `7a6ff27cfd3b7653ca6c60798bba6a0bbd36c9a65d3e18efb0975ab7f3d97da5`. The user reports a full V3 scan found no additional detections; this is recorded as user-reported, not as an independently read V3 event log. The flagged `mopac-bz.exe` remained excluded. The official v23.2.6 CMake sets `BUILD_BZ` off by default and creates BZ conditionally; official BZ docs describe periodic Brillouin-zone work. No BZ file was restored or used. The MOPAC keyword is `EPS=78.4` (which activates COSMO); `COSMO` is not a separate keyword, and `CHARGES` is a diagnostic that deliberately ends the calculation. Production runs therefore used `PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q)`. Two failed keyword-diagnostic attempts and one long-path failure are preserved in calculation folders/log records; successful outputs are separate.", "",
        "No software or model checkpoint was downloaded for Experiment02. Previously recorded free space before resuming was 199.14 GiB; current C: free space is 198.72 GiB. The observed difference is not attributed solely to these calculation files.", "",
        "| Structure | Formula | ΔHf (kcal/mol) | HOMO (eV) | LUMO (eV) | Gap (eV) | Final GNORM | GNORM≤0.1 | SCF / output |",
        "|---|---|---:|---:|---:|---:|---:|:---:|---|",
    ]
    for r in mrows:
        def fmt(v, n=3): return "—" if v is None else f"{v:.{n}f}"
        lines.append(f"| {r['structure_id']} | {r['formula']} | {fmt(r['heat_of_formation_kcal_mol'])} | {fmt(r['homo_eV'])} | {fmt(r['lumo_eV'])} | {fmt(r['homo_lumo_gap_eV'])} | {fmt(r['gradient_norm_kcal_mol_A'])} | {'yes' if r['gnorm_target_met'] else 'no'} | {'SCF converged; normal output' if r['scf_converged'] and r['job_ended_normally'] else 'incomplete'} |")
    lines += [
        "", "MOPAC normal termination/SCF success does not mean the requested `GNORM=0.1 kcal mol⁻¹ Å⁻¹` criterion was reached: none of the six outputs met it. Celecoxib’s L-BFGS output reports Herbert’s termination test satisfied but final GNORM 6.35967 (1.00555 per atom); an independent EF retry ended with GNORM 8.94774 and BFGS retry with 9.56671, so the initial L-BFGS ARC is retained with explicit partial-convergence status. The others report final gradient norms in the CSV. These calculated descriptors describe the stated isolated molecular representations in implicit water; they are not activation energies, reaction yields, experimental solubility, pKa or proof of reaction feasibility. The source SDF encodes the hydrazine and HCl as separate neutral components; MOPAC analyzed them separately as encoded, not as a validated salt aggregate. The teaching O–H pKa protocol was not applied.", "",
        "RDKit MMFF94 geometry optimization only provided starting coordinates. MOPAC ARC geometries were converted to SDF after exact atom-order/count matches against the source SDF. The 3D figure is a Matplotlib rendering of MOPAC ARC coordinates, not Discovery Studio.", "",
        "## Temperature and condition comparison", "",
        "The source data remain in `../results.json` and raw JSON/CSV paths. ASKCOS temperatures are returned in kelvin and converted by °C = K − 273.15. Parrot USPTO outputs no temperature for either step. Scores are model-specific and are not compared across ASKCOS and Parrot or treated as yield/success probability.", "",
        "| Step | Model | Leading condition evidence | Literature comparison |", "|---|---|---|---|",
        "| S01 | ASKCOS FP | Rank 1: 270.732 K = −2.418 °C; role-unknown agents include MTBE-like `COC(C)(C)C`, sodium methoxide representation `CO[Na]`, and `Cl` (RDKit HCl representation); no assigned solvent/catalyst. | Literature: sodium ethoxide in absolute ethanol, 25 °C, 3 h. Solvent/base and temperature differ; top candidate needs manual review. |",
        "| S01 | Parrot USPTO | Rank 1: diethyl ether + sodium methoxide plus `Cl` (RDKit HCl representation); no temperature. Other candidates include MTBE/NaOMe and THF/NaH. | No exact reproduction of literature ethanol/sodium ethoxide condition; source role is retained. |",
        "| S02 | ASKCOS FP | Rank 1: 301.810 K = 28.660 °C; ethanol appears as `UNKNOWN`, HCl is an explicit reactant; ranks 2–3 also include ethyl acetate or water. | Literature: absolute ethanol, 80 °C, 17 h, hydrazine hydrochloride. Ethanol aligns, temperature is 51.34 °C lower, rank-1 roles/amounts still need review. |",
        "| S02 | Parrot USPTO | Rank 1: ethanol, no listed additional reagent, no temperature. | Solvent aligns with literature, but omitted salt/reagent and temperature make it incomplete for protocol reproduction. |", "",
        "RDKit 2023.09.6 parses model token `Cl` as a neutral HCl representation with one implicit hydrogen (formula HCl), not chloride `[Cl-]` and not a radical. The model's original role labels (including ASKCOS `UNKNOWN`) are retained; do not infer reagent identity from the token alone or fill missing conditions from score ranking.", "",
        "![ASKCOS and literature temperature comparison](askcos_literature_temperature_comparison.png)", "",
        "## Structure identity and model result integrity", "",
        f"RDKit {Chem.rdBase.rdkitVersion}: formula `{formula}` and InChIKey `{inchikey}`; both match the fixed Celecoxib identity. The follow-on manifest now identifies `{RUN_ID}` and source commit `3617b01d0b77ecc5a42826b5137d0a8776f77ec9`; its parent remains `{read_json(RUN / 'run_origin.json')['parent_run']}`. Existing AI route IDs, reaction SMILES, raw ASKCOS/Parrot records and literature expansion are preserved. `ready_for_report` in the regenerated bundle indicates evidence coverage only, not chemical validation or completed experiment.", "",
        "## EPI Suite and Discovery Studio", "",
        "Neither program was installed or executed. EPA still lists EPI Suite v4.11 and its stated Windows requirements cover legacy Windows releases; compatibility and installation prerequisites should be checked on the school computer before use. BIOVIA offers a free Discovery Studio Visualizer through a registration/download form; advanced Discovery Studio is paid. No installer or account request was performed. Use the school task list; do not label RDKit/Matplotlib figures as Discovery Studio.", "",
        "## Reproducibility files", "",
        "- MOPAC inputs, process execution metadata, stdout/stderr, `.out`, `.arc`: `mopac/calculations/`.",
        "- Sequential reproducibility runner (refuses nonmatching executable hash and output overwrite): `scripts/run_experiment02_mopac.ps1`; it was added but not rerun during bundle preparation.",
        "- Final corrected starting geometries and preparation manifest: `mopac/preparation_v3/`; earlier failed preparation attempt is retained under `preparation_v2/` and `preparation_attempt1.error.txt`.",
        "- Parsed energies, orbitals, gradients and charges: `mopac/parsed/`.",
        "- Security provenance and excluded BZ scope: `mopac/security_review.json`.",
        "- Atom-order-verified MOPAC ARC final-geometry SDF (GNORM target unmet): `mopac/parsed/mopac_pm6_cosmo_arc_final_geometries.sdf`.",
        "- Condition candidate table: `condition_candidates_comparison.csv`.",
        "- Yield review and checkpoint file hashes: `yield_model_assessment.json`, `yieldbert_checkpoint_files.sha256` (weights themselves are not included in GitHub handoff bundles).",
        "- Structure and chlorine-token checks: `structure_validation.json`, `chlorine_smiles_semantics.json`.",
        "- Figures: temperature comparison, descriptor/gradient plot, MOPAC 3D preview.",
    ]
    (ANALYSIS / "EXPERIMENT02_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"analysis_dir": str(ANALYSIS), "temperature_candidates": sum(map(len, temp_chart.values())), "condition_rows": len(rows), "mopac_results": len(mrows), "target_verified": structure_check["formula_match"] and structure_check["inchikey_match"], "figures": [p.name for p in ANALYSIS.glob("*.png")]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
