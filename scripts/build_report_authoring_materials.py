#!/usr/bin/env python3
"""Build deterministic report facts and required figure assets from run evidence.

This script does not call chemistry models or write academic prose. It copies
already verified source figures, creates two deterministic temperature plots
from the retained Experiment08 CSV, and binds every fact/image to source hashes.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
from pathlib import Path


RUN_ID = "celecoxib-20261214-experiment01-askcos-local"


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def record(root: Path, rel: str) -> dict:
    path = root / rel
    if not path.is_file():
        raise ValueError(f"Required source is missing: {rel}")
    return {"path": rel.replace("\\", "/"), "sha256": sha(path), "bytes": path.stat().st_size}


def make_epi_plot(run: Path, dest: Path, step_id: str) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    csv_path = run / "analysis/experiment08/epi_temperature_comparison.csv"
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    rows = [r for r in rows if r["step_id"] == step_id and r["temperature_source"] in {"ASKCOS", "Literature SR2021 batch"}]
    if not rows:
        raise ValueError(f"No existing EPI/temperature rows for {step_id}")
    names = list(dict.fromkeys(r["analyte"] for r in rows))
    fig, ax = plt.subplots(figsize=(9.2, 4.8), constrained_layout=True)
    ylabels, y = [], 0
    for name in names:
        relevant = [r for r in rows if r["analyte"] == name]
        mp, bp = float(relevant[0]["EPI_estimated_MP_C"]), float(relevant[0]["EPI_estimated_BP_C"])
        ax.plot([mp, bp], [y, y], color="#b6c4d2", lw=4, zorder=1)
        ax.scatter([mp, bp], [y, y], marker="|", s=180, linewidths=2, color="#334155", zorder=3)
        ylabels.append(name.replace("_", " "))
        for row in relevant:
            t = float(row["temperature_C"])
            if row["temperature_source"] == "ASKCOS":
                ax.scatter(t, y, marker="o", s=55, color="#d1495b", zorder=4,
                           label="ASKCOS top-3 temperature" if "ASKCOS top-3 temperature" not in ax.get_legend_handles_labels()[1] else None)
            else:
                ax.scatter(t, y, marker="D", s=48, color="#00798c", zorder=4,
                           label="Literature reaction temperature" if "Literature reaction temperature" not in ax.get_legend_handles_labels()[1] else None)
        y += 1
    ax.set_yticks(range(len(ylabels)), ylabels)
    ax.set_xlabel("Temperature (°C); EPI Suite MP/BP are estimates for pure substances")
    ax.set_title(f"{step_id}: reported reaction temperatures vs EPI MP/BP estimates")
    ax.grid(axis="x", alpha=.25)
    ax.legend(loc="best", frameon=False)
    ax.text(.01, -.22, "Comparison does not establish solution phase, solubility, reaction feasibility, or yield.",
            transform=ax.transAxes, fontsize=8)
    dest.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(dest, dpi=220, facecolor="white")
    plt.close(fig)


def ensure_report_figures(repo: Path) -> None:
    """Materialize derived EPI comparison plots before the run bundle is built."""
    run = repo / "runs" / RUN_ID
    folder = run / "analysis/experiment08/figures"
    make_epi_plot(run, folder / "epi_s01_temperature.png", "AIZ-R01-S01")
    make_epi_plot(run, folder / "epi_s02_temperature.png", "AIZ-R01-S02")


def build(repo: Path, current: Path) -> dict:
    run = repo / "runs" / RUN_ID
    current.mkdir(parents=True, exist_ok=True)
    assets = current / "figures"
    if assets.exists():
        shutil.rmtree(assets)
    assets.mkdir(parents=True)

    source_paths = {
        "integrated_results": f"runs/{RUN_ID}/results.json",
        "integrated_manifest": f"runs/{RUN_ID}/manifest.json",
        "route_manifest": f"runs/{RUN_ID}/analysis/experiment08/figure_manifest.json",
        "conditions": f"runs/{RUN_ID}/results.json",
        "yieldbert_raw": f"runs/{RUN_ID}/raw/yields/yieldbert_uspto_milligram_exploratory.json",
        "drfp_metrics": f"runs/{RUN_ID}/analysis/experiment05/drfp_rf_metrics.json",
        "drfp_domain": f"runs/{RUN_ID}/analysis/experiment05/drfp_domain_summary.json",
        "drfp_audit": f"runs/{RUN_ID}/analysis/experiment05/uspto_yield_audit.json",
        "mopac_initial": f"runs/{RUN_ID}/analysis/experiment02/mopac/parsed/mopac_results.json",
        "mopac_followup": f"runs/{RUN_ID}/analysis/experiment03/mopac_best_results.json",
        "epi": f"runs/{RUN_ID}/analysis/experiment08/epi_properties.json",
        "epi_temperature": f"runs/{RUN_ID}/analysis/experiment08/epi_temperature_comparison.csv",
        "accessibility": f"runs/{RUN_ID}/analysis/experiment07/accessibility/approach_accessibility_summary.csv",
        "atom_mapping": f"runs/{RUN_ID}/analysis/experiment07/accessibility/atom_mapping_and_method.json",
        "experiment06": f"runs/{RUN_ID}/analysis/experiment06/experiment06_results.json",
        "experiment08": f"runs/{RUN_ID}/analysis/experiment08/experiment08_results.json",
        "synth_ex": f"runs/{RUN_ID}/verification/synthex/status.json",
    }
    sources = {key: record(repo, rel) for key, rel in source_paths.items() if (repo / rel).is_file()}
    results = load(repo / source_paths["integrated_results"])
    route = load(repo / source_paths["route_manifest"])
    drfp = load(repo / source_paths["drfp_metrics"])
    domain = load(repo / source_paths["drfp_domain"])
    dataset_audit = load(repo / source_paths["drfp_audit"])
    epi = load(repo / source_paths["epi"])
    initial = load(repo / source_paths["mopac_initial"])["results"]
    followup = load(repo / source_paths["mopac_followup"])["structures"]
    yb = load(repo / source_paths["yieldbert_raw"])
    yieldbert_outputs = []
    for output in yb.get("outputs", []):
        yieldbert_outputs.append({k: v for k, v in output.items() if k != "checkpoint"} | {
            "checkpoint_reference": Path(output.get("checkpoint", "")).name or None
        })

    descriptor_fields = ("heat_of_formation_kcal_mol", "homo_eV", "lumo_eV",
                        "homo_lumo_gap_eV", "gradient_norm_kcal_mol_A",
                        "gradient_norm_per_atom_kcal_mol_A", "gnorm_target",
                        "gnorm_target_met", "scf_converged", "job_ended_normally",
                        "optimization_termination_note", "mopac_version", "hamiltonian",
                        "mopac_wall_clock_seconds", "process_elapsed_seconds", "process_exit_code",
                        "max_geometry_cycle", "attempt_index",
                        "solvent_model", "dielectric_eps")
    initial_slim = [{k: row.get(k) for k in ("structure_id", "formula", "canonical_smiles", *descriptor_fields)
                     if k in row} for row in initial]
    followup_slim = []
    for structure in followup:
        followup_slim.append({
            "structure_id": structure.get("structure_id"),
            "formula": structure.get("formula"),
            "attempts": [{k: attempt.get(k) for k in (*descriptor_fields, "attempt", "optimization_method", "charges")
                          if k in attempt} for attempt in structure.get("attempts", [])],
            "selected_attempt_index": structure.get("selected_attempt_index"),
        })
    selected_route = next((r for r in results.get("routes", [])
                           if r.get("route_id") == results.get("selected_route_id")), None)
    facts = {
        "schema_version": 1,
        "target_id": "celecoxib",
        "integrated_run_id": RUN_ID,
        "source_records": sources,
        "route": {
            "selected_route_id": results.get("selected_route_id"),
            "selection_reason": results.get("selected_route_reason"),
            "reaction_steps": (selected_route or {}).get("steps", []),
            "all_route_candidates": results.get("routes", []),
            "literature_records": results.get("literature", []),
            "route_manifest": route,
            "ai_vs_literature": "S02 is linked to the AiZynthFinder pyrazole-forming disconnection; S01 is a literature-supported Claisen expansion, not an independent AiZynthFinder prediction.",
            "synth_ex": results.get("failures", []),
        },
        "conditions": results.get("conditions", []),
        "yields": results.get("yields", []),
        "yieldbert": {"raw_outputs": yieldbert_outputs,
                       "accepted_yield_percent": {"AIZ-R01-S01": None, "AIZ-R01-S02": None},
                       "interpretation": "Raw standardized outputs are not percentages; matching scaler/training split required to invert; no AI yield is accepted."},
        "drfp_experiment05": {
            "metrics": drfp, "domain_summary": domain, "dataset_audit": dataset_audit,
            "accepted_target_yield_percent": {"AIZ-R01-S01": None, "AIZ-R01-S02": None},
            "interpretation": "Exploratory internal holdout evaluation after official split duplication; sparse target-family rows and weak metrics do not support route-specific predictions."
        },
        "mopac": {
            "initial_experiment02": initial_slim,
            "followup_experiment03": followup_slim,
            "interpretation": "Keep runs separate; report best follow-up result alongside initial result. All six best structures remain above requested GNORM 0.1; no full geometry convergence claim. HCl was not retried. Descriptors are not yield/barrier evidence."
        },
        "epi_suite": epi,
        "temperature_comparison": f"{RUN_ID}/analysis/experiment08/epi_temperature_comparison.csv",
        "rdkit_accessibility": {
            "method": load(repo / source_paths["atom_mapping"]),
            "summary_csv": source_paths["accessibility"],
            "interpretation": "Intramolecular conformer geometry descriptors only; not intermolecular docking, reaction rate, regioselectivity, or yield. RDKit indices are zero-based; MOPAC charge indices are one-based."
        },
        "discovery_studio": {
            "status": "Experiment06 CPK/structure visualization evidence only; Experiment08 later viewport black-render failure remains a separate failed attempt.",
            "not_claimed": ["reaction-center calculation", "transition state", "energy", "quantitative accessibility"]
        },
        "harnesses": {"same_model_comparison": "not performed; no comparable no-cost/common-provider permission confirmed"},
        "interpretation_contract": {
            "allowed": ["distinguish model output, literature observation, program database value, and chemical interpretation", "cite linked source IDs and source paths"],
            "forbidden": ["convert Yield-BERT normalized output to percent without matching scaler", "replace null AI yields with literature yield", "treat EPI estimate as measurement", "call GNORM>0.1 fully optimized", "infer liquid reaction mixture from pure-substance MP/BP alone", "treat ASKCOS amt as experimental equivalents", "infer Parrot temperature", "mix initial and follow-up MOPAC values"]
        }
    }
    (current / "report_facts.json").write_text(json.dumps(facts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md = ["# Canonical report facts (generated from retained source records)", "",
          "Use this as the single-value selection map; verify any number against the linked source record. It is not a report draft.", "",
          "## Source hash registry", ""]
    for key, item in sources.items():
        md.append(f"- `{key}`: `{item['path']}` — SHA-256 `{item['sha256']}`")
    md += ["", "## Non-negotiable interpretation", "",
           "- AI yield acceptance is null for S01/S02. Literature isolated yields are separate evidence.",
           "- Use Experiment03 MOPAC follow-up values as selected comparisons while presenting Experiment02 initial values separately; no selected GNORM meets 0.1.",
           "- EPI Suite figures are estimates and pure-compound phase comparisons do not prove solution behavior.",
           "- Discovery Studio images are qualitative visualizations; RDKit accessibility is a separate computation.",
           "- Parrot temperature is not available; ASKCOS amount is not verified experimental stoichiometry.", ""]
    (current / "report_facts.md").write_text("\n".join(md), encoding="utf-8")

    figure_specs = [
        ("route_full", f"runs/{RUN_ID}/analysis/experiment08/figures/celecoxib_full_two_step_route.png", "합성 경로와 반응 메커니즘", "그림 1. 문헌 근거로 확장한 S01 Claisen 축합과 S02 pyrazole 고리화의 전체 구조 경로. AI 탐색 단계와 문헌 확장 단계를 구분한다.", 16.0),
        ("drfp_performance", f"runs/{RUN_ID}/analysis/experiment05/drfp_holdout_vs_baseline.png", "수율 모델 성능과 적용 범위", "그림 2. Experiment05 DRFP Random Forest와 학습 평균 baseline의 내부 holdout 성능 비교.", 15.5),
        ("drfp_domain", f"runs/{RUN_ID}/analysis/experiment05/drfp_domain_support.png", "수율 모델 성능과 적용 범위", "그림 3. Claisen 및 pyrazole 후보 반응의 데이터 지원 범위와 유사도 분석.", 15.5),
        ("epi_s01_temperature", None, "S01 조건 및 물성 검토", "그림 4. S01 ASKCOS 및 문헌 반응 온도와 EPI Suite 순물질 MP/BP 추정치 비교.", 15.5),
        ("epi_s02_temperature", None, "S02 조건 및 물성 검토", "그림 5. S02 ASKCOS 및 문헌 반응 온도와 EPI Suite 순물질 MP/BP 추정치 비교.", 15.5),
        ("ds_celecoxib", f"runs/{RUN_ID}/analysis/experiment06/figures/discovery_studio_celecoxib_figure.png", "구조 시각화와 반응 중심 접근성", "그림 6. Discovery Studio에서 확보한 Celecoxib 구조 시각화.", 11.0),
        ("ds_diketone", f"runs/{RUN_ID}/analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png", "구조 시각화와 반응 중심 접근성", "그림 7. Discovery Studio에서 확보한 β-diketone 중간체 구조 시각화.", 11.0),
        ("ds_hydrazine", f"runs/{RUN_ID}/analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png", "구조 시각화와 반응 중심 접근성", "그림 8. Discovery Studio에서 확보한 sulfamidophenylhydrazine 구조 시각화; 염형 해석은 입력 SDF 기록을 따른다.", 11.0),
        ("rdkit_atom_map", f"runs/{RUN_ID}/analysis/experiment08/figures/reaction_center_atom_mapping.png", "구조 시각화와 반응 중심 접근성", "그림 9. RDKit 기반 반응 중심 및 atom-index 매핑; 원자 인덱스는 0-based.", 15.5),
        ("rdkit_access_vectors", f"runs/{RUN_ID}/analysis/experiment07/figures/reaction_center_approach_vectors_3d.png", "구조 시각화와 반응 중심 접근성", "그림 10. RDKit conformer 기반 반응 중심 접근 방향의 기하학적 시각화; 수율이나 선택성의 직접 계산은 아니다.", 15.5),
    ]
    from PIL import Image
    figures = []
    for fid, source_rel, heading, caption, width in figure_specs:
        dest = assets / f"{fid}.png"
        if source_rel:
            source = repo / source_rel
            if not source.is_file():
                raise ValueError(f"Required figure source is missing: {source_rel}")
            shutil.copy2(source, dest)
        else:
            source = run / "analysis/experiment08/figures" / f"{fid}.png"
            source_rel = source.relative_to(repo).as_posix()
            if not source.is_file():
                raise ValueError(f"Derived report figure missing; prepare run bundle first: {source_rel}")
            shutil.copy2(source, dest)
        with Image.open(dest) as im:
            im.verify()
        figures.append({
            "id": fid, "path": f"figures/{dest.name}", "sha256": sha(dest),
            "source_path": source_rel, "source_sha256": sha(repo / source_rel),
            "insertion_heading": heading, "caption": caption,
            "max_width_cm": width, "alt_text": f"report-figure:{fid}",
            "bytes": dest.stat().st_size,
        })
    fig_manifest = {"schema_version": 1, "required_count": len(figures),
                    "source_run_id": RUN_ID, "figures": figures,
                    "rule": "All figures are inserted by the official renderer after the specified exact heading; Solar image links are not required. Missing anchor or asset blocks rendering."}
    (current / "required_figures.json").write_text(json.dumps(fig_manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    outline = """# Required report outline

Use these exact headings so the renderer can place figures deterministically. Solar writes all academic prose and analysis; the renderer only formats and inserts bound figures.

## 선정 이유와 연구 질문
## 모델과 연구 방법
## 합성 경로와 반응 메커니즘
## S01 조건 및 물성 검토
## S02 조건 및 물성 검토
## 수율 모델 성능과 적용 범위
## MOPAC 전자구조 분석
## 구조 시각화와 반응 중심 접근성
## 종합 논의
## 결론
## 참고문헌
"""
    (current / "report_outline.md").write_text(outline, encoding="utf-8")
    return {"facts": sha(current / "report_facts.json"), "facts_md": sha(current / "report_facts.md"),
            "figures": sha(current / "required_figures.json"), "outline": sha(current / "report_outline.md"),
            "figure_count": len(figures), "source_count": len(sources)}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--current", type=Path, required=True)
    args = parser.parse_args()
    ensure_report_figures(args.repo_root.resolve())
    result = build(args.repo_root.resolve(), args.current.resolve())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
