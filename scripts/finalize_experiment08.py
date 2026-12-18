#!/usr/bin/env python3
"""Record Experiment08 outputs without rerunning chemistry models."""
from __future__ import annotations

import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "runs" / "celecoxib-20261214-experiment01-askcos-local"
AN = RUN / "analysis" / "experiment08"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save(path: Path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def put(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def main():
    existing_manifest = AN / "experiment08_manifest.json"
    if existing_manifest.is_file():
        try:
            current = load(existing_manifest)
            listed = {item.get("path") for item in current.get("files", [])}
        except (OSError, ValueError, TypeError):
            listed = set()
        if "analysis/experiment08/figures/celecoxib_full_two_step_route.png" in listed:
            raise SystemExit(
                "Experiment08 is already finalized with the current report artifacts. "
                "Refusing to overwrite historical/latest results; use scripts/draw_full_route.py "
                "only when regenerating the derived route figure."
            )
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    epi = load(AN / "epi_properties.json")
    comparison = list(csv.DictReader((AN / "epi_temperature_comparison.csv").open(encoding="utf-8-sig", newline="")))
    mappings = load(RUN / "analysis" / "experiment07" / "accessibility" / "atom_mapping_and_method.json")
    exp06 = load(RUN / "analysis" / "experiment06" / "experiment06_results.json")
    literature = load(RUN / "raw" / "literature" / "a05b8787bf0bb1b744287434083ffb92a5e9345a87fb6237ed528726c8949d20.json")

    result = {
        "schema_version": 1,
        "experiment": "Experiment08",
        "created_utc": stamp,
        "target": "Celecoxib",
        "integrated_run": "celecoxib-20261214-experiment01-askcos-local",
        "representative_route": "AIz-R01-LITEXP",
        "scope": "EPI Suite MPBPWIN follow-up for three previously unmeasured route materials; reuses existing Experiment06/07 outputs; RDKit reaction-center visualization based on existing indexed structures; no new chemistry model call or MOPAC calculation.",
        "epi_suite": {
            "status": "INFERENCE_VERIFIED_PARTIAL_SCREEN_CAPTURE",
            "suite": "EPI Suite v4.10 observed in GUI",
            "module": "MPBPWIN v1.43",
            "additional_molecules": epi["compounds"][:3],
            "reused_molecules": epi["compounds"][3:],
            "temperature_comparison_csv": "analysis/experiment08/epi_temperature_comparison.csv",
            "temperature_comparison_rows": len(comparison),
            "additional_property_note": "Full EPI summary text also contains WSKOWWIN water-solubility and vapor-pressure model outputs; values and methods are preserved separately. These remain estimates, not measurements.",
            "execution_notes": {
                "execution_mode": "existing GUI; each inference was launched through CALCULATE and the Run Estimation Programs START modal; copied EPI summary was checked for exact submitted SMILES",
                "raw_screenshot_limitation": "The ethyl trifluoroacetate and free-base hydrazine results-pane screenshots are retained. The diketone's complete copied raw EPI summary is retained, but its result-pane screenshot was not preserved before the next GUI result replaced it; do not call the input-form capture a result screenshot.",
                "free_base_vs_salt": "The EPI calculation used neutral 4-sulfamidophenylhydrazine free base (CAS 4392-54-5, SMILES NNc1ccc(S(N)(=O)=O)cc1). The cited batch synthesis uses 4-sulfamidophenylhydrazine hydrochloride. No salt property was inferred from the free-base calculation.",
                "database_values": "EPI embedded database reference values are stored in separate fields and are not asserted to be independent literature measurements.",
            },
        },
        "conditions_and_chemistry": {
            "conditions_source": "Existing raw ASKCOS and Parrot candidate outputs; no reruns",
            "literature_source": literature["source"],
            "s01": {
                "reaction_class": "Claisen condensation",
                "askcos_top3_temperature_c": [-2.4180391341448058, -3.176131743192684, -5.033306407928478],
                "parrot_temperature": None,
                "literature_batch": {"temperature_c": 25, "solvent": "absolute ethanol", "base": "sodium ethoxide generated in situ", "duration_h": 3, "yield_percent": 100, "yield_type": "authors-reported isolated step yield"},
                "chemical_interpretation": "The literature base promotes alpha-C-H deprotonation/enolate formation and acyl substitution at ethyl trifluoroacetate. ASKCOS temperatures are below the EPI methylacetophenone MP estimate; simple liquid/solid status cannot resolve heterogeneous dissolution or mixture behavior. Ethyl trifluoroacetate is estimated above its MP and below BP across those candidate temperatures.",
            },
            "s02": {
                "reaction_class": "pyrazole cyclocondensation",
                "askcos_top3_temperature_c": [28.660078328847874, 25.95541203618052, 25.489286756515526],
                "parrot_temperature": None,
                "literature_batch": {"temperature_c": 80, "solvent": "absolute ethanol", "duration_h": 17, "yield_percent": 90, "yield_type": "authors-reported isolated step yield", "hydrazine_form": "hydrochloride salt"},
                "chemical_interpretation": "The diketone's estimated MP exceeds the ASKCOS candidate temperatures, whereas the literature 80 C condition exceeds that estimate. The hydrazine EPI values are for free base and cannot be assigned to the hydrochloride substrate. Solvent, concentration, salt form, pressure and model error prevent a phase or conversion conclusion from these comparisons.",
            },
            "ai_yields": {"AIZ-R01-S01": None, "AIZ-R01-S02": None, "reason": "No in-domain, properly scaled AI yield checkpoint validated; literature 100%/90% remains separate."},
            "parrot_temperature_note": "The existing USPTO Parrot checkpoint did not provide temperature; no values were filled.",
        },
        "discovery_studio_and_geometry": {
            "status": "PARTIAL_REUSE_WITH_RDKit_ANNOTATION; new DS reaction-center GUI work not completed",
            "existing_discovery_studio": {"product": exp06["discovery_studio_followup"]["product"], "version": exp06["discovery_studio_followup"]["version"], "figures": [x["path"] for x in exp06["discovery_studio_followup"]["images"]]},
            "new_rdkit_figure": "analysis/experiment08/figures/reaction_center_atom_mapping.png",
            "atom_mapping_source": "Experiment07 RDKit atom_mapping_and_method.json; conformers and quantitative accessibility values were not recalculated.",
            "atom_centers": {"S01": {"4-methylacetophenone_alpha_carbon": 0, "ethyl_trifluoroacetate_carbonyl_carbon": 3}, "S02": {"diketone_aryl_carbonyl_carbon": 5, "diketone_CF3_carbonyl_carbon": 8, "hydrazine_terminal_N": 0, "hydrazine_aryl_N": 1}},
            "existing_quantitative_accessibility": "Experiment07 data reused: 10 selected diketone conformers; median closest nonbonded approach clearances at 2.5 A: aryl-side carbonyl 1.781 A and 3.297 A for its two approach vectors; CF3-side carbonyl 2.666 A for both. These are isolated-molecule geometrical descriptors, not kinetics or regioselectivity predictions.",
            "new_gui_attempt": "Launching the installed DiscoveryStudio2025.exe with the existing SDF returned a window titled 'Set Up Discovery Studio' instead of the Client workspace; no setup action, molecule operation, new DS image, optimization or analysis was performed.",
        },
        "harnesses": {
            "status": "NOT_RUN_COST_PROVIDER_AND_QUOTA_UNVERIFIED",
            "versions": {"OpenCode": "2.5.1", "Pi": "1.10.0", "Feynman": "0.5.83"},
            "shared_model_and_provider": None,
            "auth_state_observation": "OpenCode auth list reported stored AIMy/OpenCode/Upstage entries and GEMINI_API_KEY as an environment source; no secret value was read or saved. This does not establish which provider each harness can use or whether a call is free.",
            "model_calls": 0,
            "reason": "No account billing/quota or shared provider mapping was confirmed. No model call was made, including Solar Pro 4; final-report budget preserved.",
            "common_task": "analysis/experiment08/harnesses/common_task.md (copied from Experiment07 template; no execution)",
            "rubric": "analysis/experiment08/harnesses/evaluation_rubric.csv",
        },
        "mopac": {"status": "NOT_REPEATED", "note": "Prior MOPAC values and pKa applicability review are reused by reference; GNORM shortfall remains; no executable was launched."},
        "provenance": {"source_experiment07_manifest": "analysis/experiment07/experiment07_manifest.json", "source_experiment07_manifest_sha256": sha(RUN / "analysis" / "experiment07" / "experiment07_manifest.json"), "source_sdf": "school_handoff/structures/celecoxib_route_structures_3d.sdf", "source_sdf_sha256": sha(ROOT / "school_handoff" / "structures" / "celecoxib_route_structures_3d.sdf"), "rdkit_version_used_for_drawings": "2023.09.6 (existing aizynth-py311 environment)"},
        "solar_pro4_called": False,
        "final_report_written": False,
    }
    save(AN / "experiment08_results.json", result)

    status_rows = [
        ["EPI Suite / MPBPWIN v1.43", "INFERENCE_VERIFIED_PARTIAL_SCREEN_CAPTURE", "Three additional inputs returned exact-SMILES-matched full summaries; two result-pane screenshots retained; one screenshot missing", "raw/episuite/*.txt; epi_properties.csv"],
        ["Discovery Studio 2025 Client", "PARTIAL_REUSED_VISUALS", "Three prior full-molecule CPK figures reused; Experiment08 launch stopped at Set Up Discovery Studio; no new DS reaction-center annotations", "../experiment06/figures/*.png"],
        ["RDKit reaction-center depictions", "VISUALIZATION_GENERATED", "Highlighted existing indexed atoms; no conformers/accessibility descriptors recalculated", "figures/reaction_center_atom_mapping.png"],
        ["RDKit accessibility quantitative analysis", "REUSED_EXPERIMENT07", "Existing conformer summary linked; no rerun", "../experiment07/accessibility/approach_accessibility_summary.csv"],
        ["OpenCode", "INSTALLED_NO_MODEL_CALL", "v2.5.1; provider/cost/quota not confirmed", "harnesses/environment_status.json"],
        ["Pi", "INSTALLED_NO_MODEL_CALL", "v1.10.0; shared provider/cost/quota not confirmed", "harnesses/environment_status.json"],
        ["Feynman", "INSTALLED_NO_MODEL_CALL", "v0.5.83; shared provider/cost/quota not confirmed", "harnesses/environment_status.json"],
        ["Same-model harness comparison", "BLOCKED_NOT_RUN", "No shared provider entitlement or zero-cost/quota status confirmed", "harnesses/run_plan.json"],
        ["AI yield", "NOT_AVAILABLE_NULL_RETAINED", "Existing Yield-BERT scale/domain issue and DRFP training coverage limitations remain", "../../experiment02/yield_model_assessment.json; ../experiment05/drfp_domain_summary.json"],
        ["MOPAC", "NOT_REPEATED", "Existing PM6/COSMO outputs reused; GNORM criterion not met", "../experiment02/mopac/parsed/mopac_results.json"],
    ]
    with (AN / "model_status.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["analysis", "status", "result_or_limitation", "evidence_paths"]); w.writerows(status_rows)

    put(AN / "harnesses" / "common_task.md", (RUN / "analysis" / "experiment07" / "harnesses" / "common_task.md").read_text(encoding="utf-8-sig") + "\n\nExperiment08 execution status: prepared/reused only; no harness was called because provider mapping, cost and quota were unverified. This template is not evidence of a completed comparison.\n")
    (AN / "harnesses" / "evaluation_rubric.csv").write_bytes((RUN / "analysis" / "experiment07" / "harnesses" / "evaluation_rubric.csv").read_bytes())
    save(AN / "harnesses" / "environment_status.json", result["harnesses"])
    save(AN / "harnesses" / "run_plan.json", {"status": result["harnesses"]["status"], "shared_model_provider": None, "solar_pro4_call": False, "task_path": result["harnesses"]["common_task"], "task_sha256": sha(AN / "harnesses" / "common_task.md"), "rubric_path": result["harnesses"]["rubric"], "rubric_sha256": sha(AN / "harnesses" / "evaluation_rubric.csv"), "blocking_reason": result["harnesses"]["reason"], "required_before_run": ["confirm same provider/model in all three harnesses", "confirm no charge and sufficient remaining quota", "record identical settings and evidence snapshot"]})
    put(AN / "logs" / "execution_notes.md", f"""# Experiment08 execution notes

- Prepared at {stamp} UTC. Existing EPI Suite GUI EPIWINNT.exe was reused; no EPI installation or package download occurred.
- The GUI CALCULATE action opened a Run Estimation Programs modal. The prior Experiment07 failure came from leaving this modal without pressing START. Experiment08 pressed START and retained copied complete EPI summaries for exact SMILES inputs.
- EPI Suite window was observed as v4.10 and MPBPWIN as v1.43. The full summary also includes other EPI estimates; only requested MP/BP values and clearly labeled supplemental outputs are used.
- The diketone summary text is retained and identity-checked, but its per-molecule results-pane screenshot was not retained before the GUI moved on. This is an evidence-capture limitation, not a failed inference.
- DiscoveryStudio2025.exe was invoked with the existing SDF and reported a window title `Set Up Discovery Studio`; no setup wizard action was taken. Prior Experiment06 Client figures remain the only DS structure views.
- OpenCode/Pi/Feynman versions and stored-provider presence were checked. No credentials were read, printed, or saved. There was no billing/quota evidence, so all model calls were withheld.
- No Solar Pro 4 call, chemical model inference, MOPAC executable, or prior model workflow was repeated.
""")
    checklist = {
        "epi_suite_additional_three_compounds": "completed; free-base hydrazine only; raw output exact-SMILES verified",
        "epi_raw_result_screen_per_compound": "partial; diketone text output retained but its dedicated result-pane screenshot missing",
        "temperature_phase_comparison": "completed; ASKCOS top-three and literature batch conditions compared; Parrot temperatures remain null",
        "discovery_studio_new_reaction_center_views": "not_completed; app launch yielded Set Up window; Experiment06 images reused",
        "rdkit_reaction_center_figure": "completed using existing atom mapping; accessibility calculation not rerun",
        "same_model_harness_comparison": "not_run; provider, cost and quota unresolved",
        "mopac": "not_repeated; prior limits preserved",
        "solar_pro4_report": "not_called; not_written",
    }
    save(AN / "checklist.json", checklist)

    report = f"""# Experiment08 — 추가 물성·반응 중심 시각화 및 제출 준비

작성 시각: {stamp} UTC  
통합 실행: `runs/celecoxib-20261214-experiment01-askcos-local/`  
대상: Celecoxib, 대표 경로 `AIz-R01-LITEXP`

## 요약

기존 EPI Suite v4.10 / MPBPWIN v1.43 GUI에서 ethyl trifluoroacetate, β-diketone, 4-sulfamidophenylhydrazine **free base**의 실제 구조 문자열을 넣어 계산하고, 결과의 SMILES와 formula를 대조했다. 결과는 모델 추정값이며 실측값이 아니다. EPI 내부 DB 일치값은 별도 표시했다. 이전 EPI Celecoxib 및 4-methylacetophenone 결과는 재사용했다.

| 입력 물질 | CAS | EPI 추정 MP (°C) | EPI 추정 BP (°C) | EPI 내부 DB 참고값 (°C) |
|---|---:|---:|---:|---|
| 4-methylacetophenone (Exp07 재사용) | 122-00-9 | 7.85 | 209.72 | MP 28; BP 226 |
| Ethyl trifluoroacetate | 383-63-1 | -85.17 | 60.16 | BP 61 |
| 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione | 720-94-5 | 56.47 | 268.17 | 없음 확인 |
| 4-sulfamidophenylhydrazine free base | 4392-54-5 | 131.93 | 351.92 | 없음 확인 |
| Celecoxib (Exp06 재사용) | 169590-42-5 | 212.62 | 500.04 | MP 158 |

EPI 값은 `epi_properties.csv`, 구조·모듈·원본 hash와 함께 `epi_properties.json`에 있다. ethyl trifluoroacetate의 BP=61 °C, log Kow DB match=1.18; 4-methylacetophenone의 MP/BP DB match=28/226 °C; celecoxib MP DB reference=158 °C는 EPI 출력 내부의 참고값이며 독립 문헌 실측값으로 확인한 값이 아니다. β-diketone 및 hydrazine free base에 해당 MPBP 실험 DB match는 이 출력에서 보이지 않았다.

## ASKCOS 및 문헌 온도와 비교

`epi_temperature_comparison.csv`에는 각 단계별 ASKCOS 세 후보와 문헌 batch 온도 두 종류를 따로 넣었다. S01 ASKCOS는 -2.418, -3.176, -5.033 °C이고 문헌 batch 조건은 absolute ethanol, in situ sodium ethoxide, 25 °C, 3 h, 저자 보고 분리 수율 100%다. 4-methylacetophenone의 EPI MP 추정 7.85 °C보다 ASKCOS 온도가 낮다(내장 DB 참고 MP는 28 °C). Ethyl trifluoroacetate의 MP 추정은 -85.17 °C, BP 추정 60.16 °C이므로 이 비교 온도에서는 모델상 융점과 끓점 사이에 해당한다.

S02 ASKCOS는 28.660, 25.955, 25.489 °C이며 문헌 batch 조건은 absolute ethanol, 80 °C, 17 h이고 저자 보고 분리 수율은 90%다. β-diketone의 EPI MP 추정 56.47 °C는 ASKCOS 후보보다 높고, 문헌 온도는 이 추정 MP보다 높다. 그러나 용매 속 용해/상태는 순물질 MP/BP로 결정할 수 없다. 실험 경로의 hydrazine은 hydrochloride 염이다. 이번 MPBP 입력은 neutral free base이므로 131.93/351.92 °C를 HCl 염 물성으로 읽지 않는다. 반응 혼합물, 절대 ethanol, 농도, 압력, 염 형성, 모델 불확실성을 고려해야 한다.

Parrot USPTO 모델이 온도를 내지 않아 모든 Parrot 온도 필드는 비어 있다. ASKCOS 온도도 반응 성공확률 또는 수율이 아니다. ASKCOS S01의 MTBE/NaOMe 및 HCl 표기와 Parrot의 ether/MTBE/THF, sodium methoxide 또는 sodium hydride 후보는 문헌의 NaOEt/absolute ethanol/25 °C와 다르다. S02 모델의 ethanol/HCl 후보와 문헌 hydrazine hydrochloride/ethanol/80 °C 조건은 부분적으로 맞지만 모델 점수는 검증된 반응확률이 아니다. SMILES `Cl`과 `[ClH]` 역할을 임의로 확정하지 않는다.

EPI v4.10 요약에는 MP/BP 외에도 WSKOWWIN v1.42 물 용해도 및 MPBPWIN 증기압 추정값이 있으나, 이는 추가적인 모델 결과일 뿐 용해 실측값이 아니다. 파일에 원값과 단위를 유지했다.

## Discovery Studio 및 구조 접근성

Experiment06 Discovery Studio 2025 Client (25.1.0.24284)의 Celecoxib, diketone, hydrazine free-base CPK 전체 구조 캡처를 재사용했다. Experiment08에서 기존 SDF를 넘겨 Client를 열려 했을 때 창 제목이 `Set Up Discovery Studio`였고 Client 작업공간이 표시되지 않았다. setup 조작은 하지 않았다. 따라서 **새 Discovery Studio 반응 중심 표시·거리 측정·접근방향 분석을 수행했다고 주장하지 않는다.**

대신 RDKit 2D 그림 `figures/reaction_center_atom_mapping.png`에서 기존 Experiment07 atom mapping으로 S01의 4-methylacetophenone α-C0와 ethyl trifluoroacetate carbonyl C3, S02 diketone carbonyl C5/C8 및 hydrazine N0/N1을 강조했다. 이는 구조 주석 그림이며 3D 접근성 계산이 아니다. Experiment07의 기존 conformer 분석과 수치는 재사용했고 새 conformer나 거리 계산은 만들지 않았다. 기존 결과는 10개 diketone conformer를 선별했고 2.5 Å 기준 두 방향의 중앙 접근 여유는 aryl 측 carbonyl에서 1.781/3.297 Å, CF3 측에서 각 2.666 Å였다. 이는 분리 분자 기하 지표이며 위치 선택성·속도·수율 예측이 아니다. 기존 3D 그림 `analysis/experiment07/figures/reaction_center_approach_vectors_3d.png`를 함께 참고한다.

## 하네스 비교와 수율 상태

OpenCode 2.5.1, Pi 1.10.0, Feynman 0.5.83 CLI가 설치되어 있음을 확인했다. OpenCode auth 목록에 저장 provider 항목이 있음을 확인했지만 같은 model/provider를 세 하네스에서 사용할 수 있는지, 비용이 없고 잔여 quota가 충분한지 확인하지 못했다. 따라서 공통 과제와 rubric은 보존했지만 모델을 호출하지 않았다. 결과 차이 분석이나 성능 순위는 없다. Solar Pro 4는 호출하지 않았다.

AI 수율은 S01/S02 모두 `null`로 유지한다. Yield-BERT 출력은 scaler/domain 검증이 없고 DRFP는 해당 반응에 적합한 검증 수율 회귀기가 아니다. 실험 문헌의 100%와 90%는 authors-reported isolated yields로 별도 보존하며 AI 수율로 쓰지 않는다. MOPAC을 재실행하지 않았으며 GNORM 미달 상태도 바꾸지 않았다.

## 재현 및 파일

- 입력/원본: `raw/episuite/` — summary text는 EPI 결과 pane의 Copy 기능으로 보존. 각 summary의 SMILES/formula를 검사.
- EPI 비교 table / structured output: `epi_properties.csv`, `epi_properties.json`, `epi_temperature_comparison.csv`.
- 시각화: `figures/askcos_temperature_epi_mp_comparison.png`, `figures/reaction_center_atom_mapping.png`.
- 코드: `scripts/build_experiment08.py`, `scripts/run_epi_suite_additional.ps1`.
- 하네스: `harnesses/common_task.md`, `harnesses/evaluation_rubric.csv`, `harnesses/run_plan.json`.
- 최신 작업 상태와 파일 hash: `experiment08_results.json`, `model_status.csv`, `experiment08_manifest.json`.

Experiment08은 EPI 세 화합물 추정값과 RDKit 반응 중심 그림 기준으로 부분 완료다. 물성 비교는 상 상태나 반응성 검증이 아니고, 새 DS GUI 분석 및 동일모델 하네스 비교는 미완료다. 최종 보고서 작성은 기존 원본·실패·한계를 포함해 진행할 수 있으나 모든 선택 분석이 완료된 것은 아니다. `ready_for_report`는 근거 기록 준비 상태일 뿐 타당성 인증이 아니다.
"""
    put(AN / "EXPERIMENT08_REPORT.md", report)

    # Provenance manifest over every Experiment08 deliverable except the manifest itself.
    files = []
    for path in sorted(p for p in AN.rglob("*") if p.is_file() and p.name != "experiment08_manifest.json"):
        rel = path.relative_to(RUN).as_posix()
        files.append({"path": rel, "bytes": path.stat().st_size, "sha256": sha(path)})
    manifest = {"schema_version": 1, "experiment": "Experiment08", "created_utc": stamp,
                "source_run": RUN.name, "source_git_commit": "eca816d0ae61a057fd49dba5cf8f03e21c9ac8c3",
                "analysis_root": "analysis/experiment08/", "files": files,
                "reused_evidence": [
                    {"path": "analysis/experiment06/experiment06_results.json", "sha256": sha(RUN / "analysis" / "experiment06" / "experiment06_results.json")},
                    {"path": "analysis/experiment07/accessibility/atom_mapping_and_method.json", "sha256": sha(RUN / "analysis" / "experiment07" / "accessibility" / "atom_mapping_and_method.json")},
                    {"path": "analysis/experiment02/condition_candidates_comparison.csv", "sha256": sha(RUN / "analysis" / "experiment02" / "condition_candidates_comparison.csv")},
                    {"path": "raw/literature/a05b8787bf0bb1b744287434083ffb92a5e9345a87fb6237ed528726c8949d20.json", "sha256": sha(RUN / "raw" / "literature" / "a05b8787bf0bb1b744287434083ffb92a5e9345a87fb6237ed528726c8949d20.json")},
                ]}
    save(AN / "experiment08_manifest.json", manifest)

    # Add an explicit follow-up entry while preserving all previous experiment data.
    run_manifest_path = RUN / "manifest.json"
    run_manifest = load(run_manifest_path)
    run_manifest["experiment08_followup"] = {"status": "partial_success", "report": "analysis/experiment08/EXPERIMENT08_REPORT.md",
        "results": "analysis/experiment08/experiment08_results.json", "status_table": "analysis/experiment08/model_status.csv",
        "manifest": "analysis/experiment08/experiment08_manifest.json", "manifest_sha256": sha(AN / "experiment08_manifest.json"),
        "summary": "Three additional MPBPWIN outputs verified by input SMILES; RDKit reaction-center illustration and phase comparison generated. Dedicated DS reaction-center GUI work and same-model harness calls remain incomplete due GUI setup window and unverified cost/provider/quota.",
        "solar_pro4_called": False, "final_report_written": False}
    save(run_manifest_path, run_manifest)

    results_path = RUN / "results.json"
    results = load(results_path)
    results.setdefault("supplementary_analyses", {})["experiment08"] = {
        "status": "partial", "raw_path": "analysis/experiment08/experiment08_results.json", "report_path": "analysis/experiment08/EXPERIMENT08_REPORT.md",
        "evidence_paths": ["analysis/experiment08/model_status.csv", "analysis/experiment08/experiment08_manifest.json",
            "analysis/experiment08/epi_properties.csv", "analysis/experiment08/epi_properties.json", "analysis/experiment08/epi_temperature_comparison.csv",
            "analysis/experiment08/checklist.json", "analysis/experiment08/logs/execution_notes.md",
            "analysis/experiment08/raw/episuite/experiment08_ethyl_trifluoroacetate_epi_summary.txt",
            "analysis/experiment08/raw/episuite/experiment08_diketone_epi_summary.txt",
            "analysis/experiment08/raw/episuite/experiment08_sulfamidophenylhydrazine_freebase_epi_summary.txt",
            "analysis/experiment08/harnesses/environment_status.json", "analysis/experiment08/harnesses/run_plan.json"],
        "figure_paths": ["analysis/experiment08/figures/askcos_temperature_epi_mp_comparison.png", "analysis/experiment08/figures/reaction_center_atom_mapping.png",
            "analysis/experiment07/figures/reaction_center_approach_vectors_3d.png",
            "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
            "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
            "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png"],
        "notes": "New highlighted atom figure is RDKit 2D. Experiment06 images are actual prior Discovery Studio Client figures; Experiment08 did not create new DS reaction-center views. No AI yields accepted."}
    save(results_path, results)

    for config_path in (ROOT / "config" / "project.json", RUN / "config.json"):
        config = load(config_path)
        report_settings = config.setdefault("report", {})
        report_settings.update({"limit_pages": 20, "suggested_pages": "about 15 pages; maximum 20", "body_font_size_pt": 11, "format": "DOCX", "language": "Korean", "authoring_model": "selected by user at the actual writing session"})
        config.setdefault("optional_analyses", {}).update({
            "episuite": "Experiment08: MPBPWIN v1.43 estimates for ethyl trifluoroacetate, beta-diketone, and neutral hydrazine free base; reuse Experiment06/07 for Celecoxib and 4-methylacetophenone. Distinguish EPI internal references and literature data.",
            "discovery_studio": "Experiment06 complete CPK images reused. Experiment08 new DS reaction-center work not completed; RDKit atom highlight figure is not DS output.",
            "rdkit_accessibility": "Reuse Experiment07 data; no conformer or quantitative accessibility rerun in Experiment08.",
            "harness_comparison": "Experiment08 not run: provider mapping and no-charge/remaining quota not established. Solar Pro 4 was not called.",
            "mopac": "Experiment02/03 outputs only; GNORM target unmet; no Experiment08 execution.",
        })
        save(config_path, config)

    # Keep historical sections; append a latest, authoritative section and update stale latest pointers.
    skill = ROOT / "skill" / "synthesis-report" / "SKILL.md"
    s = skill.read_text(encoding="utf-8-sig")
    s = s.replace("the Experiment06 Celecoxib results and Experiment07에서 실제 계산한 4-methylacetophenone 결과만 인용한다.", "Experiment06 Celecoxib, Experiment07 4-methylacetophenone, and Experiment08의 ethyl trifluoroacetate·β-diketone·4-sulfamidophenylhydrazine free base 결과만 인용한다.")
    s = s.replace("the other three reactants' EPI properties are not calculated", "Experiment08의 세 추가 EPI 입력 물질은 계산했으며 raw summary와 manifest hash를 확인한다")
    s = s.replace("Experiment07 and later analyses are added under the relevant Experiment folder", "Experiment07 and later analyses through Experiment08 are added under the relevant Experiment folder")
    s += """

## 12. Experiment08 — EPI phase comparison, atom maps and optional harness gate

Read `analysis/experiment08/EXPERIMENT08_REPORT.md`, `experiment08_results.json`, `model_status.csv`, and `experiment08_manifest.json`. Experiment08 added MPBPWIN estimates for ethyl trifluoroacetate, 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione, and neutral 4-sulfamidophenylhydrazine free base. The reaction literature uses the hydrochloride salt; do not assign free-base properties to the salt. Reuse prior Celecoxib and 4-methylacetophenone results.

Use `epi_temperature_comparison.csv` and its figure to compare ASKCOS candidate temperatures and the separate SR2021 literature temperatures against MPBPWIN pure-component estimates. Parrot temperature remains missing. EPI internal database matches are not independent measurements. Phase comparison does not establish dissolution, reaction feasibility, yield, or success.

The new `reaction_center_atom_mapping.png` is RDKit 2D annotation. Experiment07 accessibility values and Experiment06 Discovery Studio CPK captures are linked as prior work. Experiment08 did not create new Discovery Studio reaction-center views because the launch opened `Set Up Discovery Studio`; do not attribute RDKit analysis to Discovery Studio.

OpenCode/Pi/Feynman CLI versions were available, but no identical model/provider with verified zero-cost entitlement and quota was established. No harness model call was made. Keep that comparison marked not run. Existing AI yield values remain null, MOPAC GNORM remains unmet, and Solar Pro 4 was not called.
"""
    put(skill, s)

    models = ROOT / "skill" / "synthesis-report" / "references" / "models.md"
    put(models, models.read_text(encoding="utf-8-sig") + """

## Experiment08 additions

- EPI Suite v4.10 / MPBPWIN v1.43: new actual GUI summary outputs for ethyl trifluoroacetate, the beta-diketone, and neutral hydrazine free base are in the Experiment08 raw folder. EPI estimates are not measurements; internal database matches are separate fields. Hydrazine free base is not the hydrochloride reactant used in the literature.
- Discovery Studio 2025 Client: only Experiment06 CPK images are direct DS evidence. Experiment08's new highlighted atom image is RDKit 2D; no new DS chemistry/geometry calculation.
- OpenCode 2.5.1, Pi 1.10.0, Feynman 0.5.83 were locally available. Same-model comparison was not run because shared provider, cost and quota could not be verified.
- AI yield remains null. Existing MOPAC calculations are not repeated and still miss the recorded GNORM criterion.
""")
    contract = ROOT / "skill" / "synthesis-report" / "references" / "result-contract.md"
    put(contract, contract.read_text(encoding="utf-8-sig") + """

## Experiment08 contract

Link `results.supplementary_analyses.experiment08` to its JSON/report, evidence and figure paths. Keep EPI estimates separate from EPI internal references and literature measurements. Validate each EPI raw summary's current SMILES against the intended analyte; represent the hydrazine input as free base and state the literature hydrochloride mismatch. Missing screenshot evidence stays missing. The RDKit reaction-center illustration is not Discovery Studio output. A not-run harness experiment and missing AI yields remain explicit. Preserve Experiment01–07 records.
""")
    rules = ROOT / "skill" / "synthesis-report" / "references" / "report-rules.md"
    put(rules, rules.read_text(encoding="utf-8-sig") + """

## Experiment08 results

Use the Experiment08 EPI MPBPWIN results only as model estimates. Separate embedded EPI database matches from literature observations. Compare pure-component MP/BP estimates with model and literature temperatures while explaining solvent, salt, mixture, pressure, and concentration limits. The hydrazine calculation used free base whereas the literature uses hydrochloride. Cite the RDKit atom-map figure as a structural annotation, cite Experiment07 approach descriptors by their own method, and use Experiment06 images for Discovery Studio. Do not claim a new Experiment08 DS analysis or harness comparison. Keep unsupported AI yields null and literature yields separate.
""")

    status = ROOT / "docs" / "STATUS.md"
    put(status, status.read_text(encoding="utf-8-sig") + f"""

## Experiment08 — current latest follow-up ({stamp})

- Three additional EPI Suite EPI v4.10 / MPBPWIN v1.43 analyses returned exact-input matched outputs: ethyl trifluoroacetate MP -85.17 °C / BP 60.16 °C; beta-diketone 56.47 / 268.17 °C; neutral hydrazine free base 131.93 / 351.92 °C. Values are estimates. Existing Celecoxib and 4-methylacetophenone values are reused. The hydrazine hydrochloride literature salt was not calculated.
- ASKCOS S01 temperatures are -2.418, -3.176, -5.033 °C; S02 temperatures are 28.660, 25.955, 25.489 °C. Literature batch conditions remain 25 °C and 80 °C respectively. Parrot temperature is unavailable. The comparison is pure-component only and is not a reaction outcome prediction.
- New RDKit highlighted atom map and temperature/phase graphic are in `analysis/experiment08/figures/`. Experiment07 accessibility calculation and Experiment06 DS CPK images are reused. New DS reaction-center operations were not completed; the attempted launch opened `Set Up Discovery Studio`.
- OpenCode/Pi/Feynman versions are recorded, but same-provider cost/quota could not be established; no harness model calls were made. No Solar Pro 4 call.
- AI yield remains null; no MOPAC execution; existing GNORM limitation is unchanged. Report and manifest preserve a missing per-molecule EPI result screenshot for the diketone even though its text summary is complete.
- See `analysis/experiment08/EXPERIMENT08_REPORT.md`, results, model status, and SHA-256 manifest. `ready_for_report` continues to mean linked evidence coverage only.
""")

    readme = ROOT / "README.md"
    r = readme.read_text(encoding="utf-8-sig")
    r = r.replace("### Latest experiment status: Experiment07", "### Latest experiment status: Experiment08")
    r += """

Experiment08 adds three MPBPWIN property estimates and compares them with ASKCOS and literature temperatures; it also adds RDKit reaction-center annotations. Experiment06 Discovery Studio images are reused. New Discovery Studio reaction-center visualization and same-model harness comparison remain unrun for recorded reasons; no Solar Pro 4 call was made. See the Experiment08 report, results, and manifest under the integrated run.
"""
    put(readme, r)

    open_start = """# 모델 공통 보고서 작성 준비 — OrganicSynthesisFinal

1. 저장소의 `skill/synthesis-report/SKILL.md`와 `references/` 전체, 통합 run의 `manifest.json`, `results.json`, 최신 `report_bundle.json` 및 Experiment01–08 연결 원본·그림을 읽는다.
2. 최신 Experiment08 문서를 기준으로 EPI Suite 추정값, EPI 내부 database 참고값, 문헌값, AI 출력, 화학적 해석을 분리한다. hydrazine EPI는 free base이며 문헌 투입물은 hydrochloride salt다.
3. 조건은 `AIz-R01-LITEXP`의 S01/S02만 사용하고 원래 score·단위·누락값을 보존한다. Parrot temperature는 미제공이다. Yield-BERT와 DRFP가 채택한 AI yield는 null이며 문헌 100%/90%는 별도 보고한다.
4. Experiment06 Discovery Studio 전체 CPK 그림, Experiment07 접근성 분석, Experiment08 RDKit atom-map 및 온도/물성 그림을 실제 경로와 caption으로 연결한다. RDKit 그림을 Discovery Studio 결과로 표현하지 않는다.
5. SynthEx 실패, MOPAC GNORM 미달, 수율 체크포인트의 한계, Experiment08 미완료 DS/harness 항목을 숨기지 않는다. ready_for_report는 기록 충족이지 화학적 인증이 아니다.
6. 한국어 학술 DOCX를 본문 11pt, 최대 20쪽(권장 약 15쪽)으로 작성하고 출처·실패·한계를 포함한다. 표와 구조 그림은 실제 bundle에 있는 것만 쓴다.
7. 사용자가 선택한 모델이 최종 본문을 작성한다. 교수님의 Solar Pro 4 조건은 과제 제출 안내이며 소프트웨어 실행 제한이 아니다. 실제 harness/provider/model 및 확인 가능한 설정을 세션 기록에 남기고, 확인할 수 없는 값은 unverified로 표시한다. 이 요청 파일을 준비하는 과정에서는 모델/API 호출을 하지 않았다.
"""
    put(ROOT / "OPEN_CODE_START.md", open_start)
    put(ROOT / "prompts" / "REPORT_IN_OPEN_CODE.md", """# 보고서 작성 요청 지침

먼저 `skill/synthesis-report/SKILL.md`, references 전체, 최신 통합 run의 `report_bundle.json`, Experiment01–08 원본과 그림을 읽는다. 실험 근거 없는 값을 만들지 말고, 부족/미완료 결과를 상태와 이유로 기록한다. Experiment08 EPI estimates, EPI embedded DB reference values, literature measurements, AI predictions, and chemical interpretation must remain distinct. The hydrazine estimate is for free base while the literature uses hydrochloride. Cite Experiment06 Discovery Studio CPK screenshots only as DS output; Experiment08 reaction-center drawing is RDKit. Parrot temperature and accepted AI yields remain null.

작성 조건: Celecoxib, 한국어 학술 문체, DOCX, 본문 11 pt, 총 20쪽 이하(약 15쪽 목표), 실제 경로 구조도·단계별 조건/수율·모델 역할/한계·추가 분석·실패·참고문헌 포함. `ready_for_report`는 근거 연결 상태다.

현재 파일은 내부 작성 지침이며, 선택된 모델 호출이나 최종 보고서 본문을 포함하지 않는다. Solar Pro 4는 교수님의 제출 요건 안내일 뿐 작성 프로그램의 제한이 아니다.
""")

    print(json.dumps({"experiment08_report": str(AN / "EXPERIMENT08_REPORT.md"), "manifest_files": len(files), "run_manifest_updated": True}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
