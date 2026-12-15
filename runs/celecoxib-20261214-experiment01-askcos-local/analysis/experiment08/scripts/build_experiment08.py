from __future__ import annotations

import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from rdkit import Chem, rdBase
from rdkit.Chem import Draw

HERE = Path(__file__).resolve().parent
ANALYSIS = HERE.parent
RUN = ANALYSIS.parent.parent
REPO = RUN.parent.parent
RAW = ANALYSIS / "raw" / "episuite"
FIG = ANALYSIS / "figures"
FIG.mkdir(parents=True, exist_ok=True)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def parse_epi(name: str, cas: str, smiles: str, source: str, *, formula=None,
              database_mp=None, database_bp=None, screenshot=None):
    raw_path = RAW / source
    text = raw_path.read_text(encoding="utf-8-sig")
    got = re.search(r"^SMILES\s*:\s*(.+?)\s*$", text, re.M)
    if not got or got.group(1) != smiles:
        raise ValueError(f"EPI output structure mismatch for {name}: {got.group(1) if got else 'missing'}")
    molf = re.search(r"^MOL FOR:\s*(.+?)\s*$", text, re.M)
    mod = re.search(r"Boiling Pt, Melting Pt, Vapor Pressure Estimations \(MPBPWIN ([^)]+)\)", text)
    bp = re.search(r"^\s*Boiling Pt \(deg C\):\s*([-+0-9.Ee]+)\s*\(([^)]+)\)", text, re.M)
    mp = re.search(r"^\s*Melting Pt \(deg C\):\s*([-+0-9.Ee]+)\s*\(([^)]+)\)", text, re.M)
    vp = re.search(r"^\s*VP\(mm Hg,25 deg C\):\s*([-+0-9.Ee]+)\s*\(([^)]+)\)", text, re.M)
    ws = re.search(r"^\s*Water Solubility at 25 deg C \(mg/L\):\s*([-+0-9.Ee]+)", text, re.M)
    wsf = re.search(r"^\s*Wat Sol \(v1\.01 est\) =\s*([-+0-9.Ee]+)\s*mg/L", text, re.M)
    if not (mod and bp and mp):
        raise ValueError(f"Required MPBP fields missing for {name}")
    return {
        "name": name, "cas": cas, "input_smiles": smiles, "formula": formula or (molf.group(1).strip() if molf else None),
        "suite_version_observed": "EPI v4.10", "module": f"MPBPWIN {mod.group(1)}",
        "predicted_mp_c": float(mp.group(1)), "mp_method": mp.group(2),
        "predicted_bp_c": float(bp.group(1)), "bp_method": bp.group(2),
        "predicted_vapor_pressure_mm_hg_25c": float(vp.group(1)) if vp else None,
        "vapor_pressure_method": vp.group(2) if vp else None,
        "wskowwin_water_solubility_mg_l_25c": float(ws.group(1)) if ws else None,
        "water_solubility_source": "WSKOWWIN v1.42 in EPI summary; estimate" if ws else None,
        "fragment_water_solubility_estimate_mg_l": float(wsf.group(1)) if wsf else None,
        "epi_internal_database_mp_c": database_mp, "epi_internal_database_bp_c": database_bp,
        "raw_summary": f"analysis/experiment08/raw/episuite/{source}",
        "raw_summary_sha256": sha(raw_path),
        "raw_summary_file_modified_local": datetime.fromtimestamp(raw_path.stat().st_mtime).astimezone().isoformat(timespec="seconds"),
        "screenshot": f"analysis/experiment08/raw/episuite/{screenshot}" if screenshot else None,
        "screenshot_status": "EPI results pane captured" if screenshot else "No molecule-specific results-pane screenshot retained; copied complete raw text is primary evidence.",
    }


def draw_reaction_centers():
    panels = [
        ("S01 · 4-methylacetophenone", "CC(=O)c1ccc(C)cc1", [0], ["α-C 0"]),
        ("S01 · ethyl trifluoroacetate", "CCOC(=O)C(F)(F)F", [3], ["C=O carbon 3"]),
        ("S02 · β-diketone", "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1", [5, 8], ["aryl C=O C5", "CF₃ C=O C8"]),
        ("S02 · hydrazine free base", "NNc1ccc(S(N)(=O)=O)cc1", [0, 1], ["terminal N0", "aryl N1"]),
    ]
    legends = []
    mols = []
    for title, smi, idx, labels in panels:
        m = Chem.MolFromSmiles(smi)
        if m is None or any(i >= m.GetNumAtoms() for i in idx):
            raise ValueError(f"Invalid atom mapping for {title}")
        m.SetProp("_Name", title)
        mols.append(m)
        legends.append(title + "\n" + ", ".join(labels))
    options = Draw.MolDrawOptions()
    options.legendFontSize = 15
    image = Draw.MolsToGridImage(
        mols, molsPerRow=2, subImgSize=(640, 410), legends=legends,
        highlightAtomLists=[[0], [3], [5, 8], [0, 1]], useSVG=False, drawOptions=options,
        returnPNG=False,
    )
    path = FIG / "reaction_center_atom_mapping.png"
    image.save(path)
    return path


def main():
    epi = [
        parse_epi("Ethyl trifluoroacetate", "383-63-1", "CCOC(=O)C(F)(F)F", "experiment08_ethyl_trifluoroacetate_epi_summary.txt", formula="C4H5F3O2", database_bp=61, screenshot="experiment08_epi_results_screen.png"),
        parse_epi("4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione", "720-94-5", "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1", "experiment08_diketone_epi_summary.txt", formula="C11H9F3O2"),
        parse_epi("4-sulfamidophenylhydrazine free base", "4392-54-5", "NNc1ccc(S(N)(=O)=O)cc1", "experiment08_sulfamidophenylhydrazine_freebase_epi_summary.txt", formula="C6H9N3O2S", screenshot="experiment08_sulfamidophenylhydrazine_freebase_epi_screen.png"),
    ]
    old = read_json(ANALYSIS.parent / "experiment07" / "raw" / "episuite" / "episuite_experiment07_results.json")
    p = old["tested_compound"]
    epi.append({"name": "4-methylacetophenone", "cas": p["cas"], "input_smiles": p["input_smiles"], "formula": p["formula"], "suite_version_observed": "EPI v4.10", "module": "MPBPWIN v1.43", "predicted_mp_c": p["predictions"]["selected_mp_c"], "mp_method": p["predictions"]["selected_mp_method"], "predicted_bp_c": p["predictions"]["bp_c"], "bp_method": p["predictions"]["bp_method"], "epi_internal_database_mp_c": p["database_reference"]["mp_c"], "epi_internal_database_bp_c": p["database_reference"]["bp_c"], "raw_summary": p["raw"], "raw_summary_sha256": sha(RUN / p["raw"])})
    e06 = read_json(ANALYSIS.parent / "experiment06" / "experiment06_results.json")["epi_suite"]["predicted_properties"]
    celecoxib = {"name": "Celecoxib", "cas": "169590-42-5", "input_smiles": read_json(REPO / "inputs" / "celecoxib.json")["smiles"], "formula": "C17H14F3N3O2S", "suite_version_observed": "EPI v4.10", "module": "MPBPWIN v1.43", "predicted_mp_c": e06["melting_point"]["value"], "mp_method": e06["melting_point"]["method"], "predicted_bp_c": e06["boiling_point"]["value"], "bp_method": e06["boiling_point"]["method"], "epi_internal_database_mp_c": 158, "raw_summary": "analysis/experiment06/epi_suite/celecoxib_epiw_summary_transcription.txt", "raw_summary_sha256": sha(ANALYSIS.parent / "experiment06" / "epi_suite" / "celecoxib_epiw_summary_transcription.txt"), "reused_from": "Experiment06; not rerun"}
    epi.append(celecoxib)
    (ANALYSIS / "epi_properties.json").write_text(json.dumps({"source": "EPI Suite local GUI output, observed EPI v4.10; MPBPWIN v1.43; EPI-derived values are estimates, not measurements; database reference fields are separate.", "compounds": epi}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    with (ANALYSIS / "epi_properties.csv").open("w", newline="", encoding="utf-8-sig") as f:
        fields = list(dict.fromkeys(k for item in epi for k in item.keys()))
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(epi)

    conditions = pd.read_csv(ANALYSIS.parent / "experiment07" / "epi_temperature_property_comparison.csv")
    conditions = conditions[conditions.model_id.eq("askcos_context_recommender")].drop_duplicates(["step_id", "rank"])
    lookup = {x["name"].lower(): x for x in epi}
    analyte_map = {
        "AIZ-R01-S01": [("4-methylacetophenone", "4-methylacetophenone"), ("ethyl_trifluoroacetate", "Ethyl trifluoroacetate")],
        "AIZ-R01-S02": [("beta-diketone", "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione"), ("hydrazine", "4-sulfamidophenylhydrazine free base")],
    }
    rows = []
    for _, c in conditions.iterrows():
        for label, key in analyte_map[c.step_id]:
            r = lookup[key.lower()]
            temp = float(c.temperature_c)
            mpv, bpv = r["predicted_mp_c"], r["predicted_bp_c"]
            rows.append({"step_id": c.step_id, "temperature_source": "ASKCOS", "candidate_rank": int(c["rank"]), "temperature_C": temp,
                         "analyte": label, "form": "neutral free base" if label == "hydrazine" else "neutral molecule",
                         "EPI_estimated_MP_C": mpv, "EPI_estimated_BP_C": bpv,
                         "temperature_minus_MP_C": round(temp - mpv, 3), "temperature_minus_BP_C": round(temp - bpv, 3),
                         "pure_component_phase_screen_at_comparison_temperature": "above EPI MP estimate; below EPI BP estimate" if mpv < temp < bpv else ("below EPI MP estimate" if temp < mpv else "above EPI BP estimate"),
                         "Parrot_temperature": None,
                         "interpretation_limit": "pure-substance model comparison only; reaction solvent, mixture, pressure, concentration and uncertainty can change phase/solubility"})
    literature = read_json(RUN / "raw" / "literature" / "a05b8787bf0bb1b744287434083ffb92a5e9345a87fb6237ed528726c8949d20.json")
    literature_temps = {"LIT-SR2021-BATCH-S1": 25.0, "LIT-SR2021-BATCH-S2": 80.0}
    for step in literature["steps"]:
        step_id = "AIZ-R01-S01" if step["step_id"].endswith("S1") else "AIZ-R01-S02"
        for label, key in analyte_map[step_id]:
            r = lookup[key.lower()]
            temp = literature_temps[step["step_id"]]
            mpv, bpv = r["predicted_mp_c"], r["predicted_bp_c"]
            rows.append({"step_id": step_id, "temperature_source": "Literature SR2021 batch", "candidate_rank": None, "temperature_C": temp,
                         "analyte": label, "form": "free-base proxy; literature uses hydrochloride salt" if label == "hydrazine" else "neutral molecule",
                         "EPI_estimated_MP_C": mpv, "EPI_estimated_BP_C": bpv,
                         "temperature_minus_MP_C": round(temp - mpv, 3), "temperature_minus_BP_C": round(temp - bpv, 3),
                         "pure_component_phase_screen_at_comparison_temperature": "above EPI MP estimate; below EPI BP estimate" if mpv < temp < bpv else ("below EPI MP estimate" if temp < mpv else "above EPI BP estimate"),
                         "Parrot_temperature": None,
                         "interpretation_limit": "literature solvent is absolute ethanol; pure-component comparison does not determine dissolved state; hydrazine is salt/free-base mismatch"})
    pd.DataFrame(rows).to_csv(ANALYSIS / "epi_temperature_comparison.csv", index=False, encoding="utf-8-sig")
    plt.figure(figsize=(11, 5.8))
    plot_rows = [
        ("S01 · 4-methylacetophenone", "AIZ-R01-S01", "4-methylacetophenone"),
        ("S01 · ethyl trifluoroacetate", "AIZ-R01-S01", "ethyl_trifluoroacetate"),
        ("S02 · β-diketone", "AIZ-R01-S02", "beta-diketone"),
        ("S02 · hydrazine free base", "AIZ-R01-S02", "hydrazine"),
    ]
    row_frame = pd.DataFrame(rows)
    for yi, (label, step_id, analyte) in enumerate(plot_rows):
        rec = next(x for x in epi if (x["name"].lower() == analyte.lower().replace("_", " ") or (analyte == "beta-diketone" and x["name"].startswith("4,4,4-trifluoro")) or (analyte == "hydrazine" and "hydrazine free base" in x["name"])))
        mpv, bpv = rec["predicted_mp_c"], rec["predicted_bp_c"]
        plt.hlines(yi, mpv, bpv, color="#777777", linewidth=4, alpha=0.65, label="EPI estimated pure-component MP–BP range" if yi == 0 else None)
        plt.scatter([mpv, bpv], [yi, yi], marker="|", s=160, color="#333333", zorder=3)
        selected = row_frame[(row_frame.step_id == step_id) & (row_frame.analyte == analyte)]
        for rank, (_, rec_row) in enumerate(selected[selected.temperature_source.eq("ASKCOS")].iterrows(), start=1):
            temp = float(rec_row.temperature_C)
            yj = yi + (rank - 2) * 0.22
            plt.scatter(temp, yj, s=44, color="#377eb8" if step_id.endswith("S01") else "#e41a1c", marker="o", zorder=4,
                        label=f"ASKCOS {step_id} candidate temperatures" if yi in (0, 2) and rank == 1 else None)
            plt.annotate(f"#{rank}", (temp, yj), xytext=(0, 5), textcoords="offset points", ha="center", fontsize=8)
        for _, rec_row in selected[selected.temperature_source.str.startswith("Literature")].iterrows():
            plt.scatter(float(rec_row.temperature_C), yi, s=68, color="#4daf4a", marker="D", zorder=5,
                        label="Literature batch temperature" if yi == 0 else None)
    plt.yticks(range(len(plot_rows)), [x[0] for x in plot_rows])
    plt.xlabel("Temperature (°C); range endpoints are EPI MP and BP estimates")
    plt.ylabel("Substrate (neutral molecule input)")
    plt.title("ASKCOS candidate temperatures vs EPI Suite pure-component phase estimates")
    plt.grid(axis="x", alpha=0.25)
    plt.legend(loc="lower right", fontsize=8)
    plt.tight_layout()
    plt.savefig(FIG / "askcos_temperature_epi_mp_comparison.png", dpi=180)
    plt.close()
    draw_reaction_centers()
    (ANALYSIS / "figure_captions.md").write_text(
        "# Experiment08 figure captions\n\n"
        "- `figures/reaction_center_atom_mapping.png`: RDKit 2D structural depictions highlighting S01 alpha-C of 4-methylacetophenone (atom 0), electrophilic carbonyl C of ethyl trifluoroacetate (atom 3), S02 diketone carbonyl carbons (atoms 5 and 8), and hydrazine nitrogens (atoms 0 and 1). Atom indices match the Experiment07 SDF mapping/analysis. These are structure annotations, not Discovery Studio calculations.\n"
        "- `figures/askcos_temperature_epi_mp_comparison.png`: ASKCOS Kelvin output converted to Celsius and literature batch temperature (green diamond) compared with each EPI estimated MP–BP range (gray line). Use the CSV for exact pairings. This plot does not represent reaction feasibility or solubility.\n"
        "- Experiment06 `figures/discovery_studio_celecoxib_figure.png`, `...diketone_intermediate_fit.png`, and `...sulfamidophenylhydrazine_figure.png` are reused Discovery Studio 2025 Client CPK screenshots; no new DS calculation or reaction-center annotation was performed in Experiment08.\n",
        encoding="utf-8")
    print(json.dumps({"rdkit": rdBase.rdkitVersion, "new_epi_compounds": [x["name"] for x in epi[:3]], "temperature_rows": len(rows), "figures": ["figures/reaction_center_atom_mapping.png", "figures/askcos_temperature_epi_mp_comparison.png"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
