# Solar Pro 4 report writing request

Write the Korean organic-synthesis course report from the latest verified evidence. Solar Pro 4 must author the report body. Requested model `upstage/solar-pro4` and OpenCode `opencode v2.6.1` are handoff metadata, not proof of the active session identity. Preserve the user's actual provider, model, and reasoning selections; record verified and unverified settings separately.

First read and follow the current repository `skill/synthesis-report/SKILL.md` and every referenced document. The current Skill and current report bundle are authoritative. Historical prompts, old handoff text, and statuses captured during earlier experiments are history only; they cannot override the current Skill or bundle. If the bundle is stale or a hash check fails, stop writing and use the Skill's offline refresh procedure.

Target `celecoxib`, run `celecoxib-20261214-experiment01-askcos-local`. This is the sole active handoff at `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`; do not search for or open any historical handoff or report. First verify the fixed request prompt, this handoff manifest, the root report bundle, canonical `report_facts.json`, `required_figures.json`, `report_outline.md`, and all bound source hashes. Any missing file or mismatch means stop with no fallback. Canonical facts are the single-value selection map derived from retained originals; initial and follow-up calculations remain separate. Use the exact headings from `report_outline.md`. The official renderer inserts each required figure after its specified heading; do not substitute, omit, duplicate, or relabel figures. Do not rerun experiments or make model/API calls. Separate AI estimates, literature observations, embedded program references, chemical interpretation, failures, and missing values. Never invent numerical results, conditions, citations, or figures. `ready_for_report` is record coverage, not chemical validation.

Save the Solar-authored Markdown and a completed review record only under `report/staging/<session-id>/`. Use `scripts/finalize_report.py` as the sole official release path; it independently verifies current handoff, content review, actual Word/LibreOffice rendering, page count, format, and output hashes. Never write to `report/final/` directly. Any failed, missing, or unverified gate blocks release; do not fallback. For Celecoxib, retain all chemical semantic checks, correct molecule/step/atom mapping, distinct model outputs, and manual figure/mechanism review. Automated gates do not certify chemistry. The finalizer produces requested formats from one DOCX body, with both DOCX and PDF as default. If a correction is needed, regenerate the draft from the current Skill/evidence; do not manually edit report prose.

## Canonical report facts (read before drafting)

```markdown
# Canonical report facts (generated from retained source records)

Use this as the single-value selection map; verify any number against the linked source record. It is not a report draft.

## Source hash registry

- `integrated_results`: `runs/celecoxib-20261214-experiment01-askcos-local/results.json` — SHA-256 `0cd664cad9947d96efb4e2ff764c0e213c14d85ee2bc257c19f5e799666ed456`
- `integrated_manifest`: `runs/celecoxib-20261214-experiment01-askcos-local/manifest.json` — SHA-256 `2c0afe3e894085bfc06850584e5ccc53470e1617c465a7f3bd4807f6f177bd02`
- `route_manifest`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/figure_manifest.json` — SHA-256 `c069a3b3eca91d8323a2dfb53198587d4d0d3f82f145afa12d0dea781a28a8de`
- `conditions`: `runs/celecoxib-20261214-experiment01-askcos-local/results.json` — SHA-256 `0cd664cad9947d96efb4e2ff764c0e213c14d85ee2bc257c19f5e799666ed456`
- `yieldbert_raw`: `runs/celecoxib-20261214-experiment01-askcos-local/raw/yields/yieldbert_uspto_milligram_exploratory.json` — SHA-256 `f9b80b8b9c52a476817e4d41abcb5529fb873156cfd2bba5b231dda9e1769a3f`
- `drfp_metrics`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/drfp_rf_metrics.json` — SHA-256 `79147366438b67fe6f1bcc108f0c07ad8748f150956f60eab97b48de6d82ddca`
- `drfp_domain`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/drfp_domain_summary.json` — SHA-256 `3bf57c52a98856c41736f23a580dee79e8ee8c8982834da39606df8cc378bee8`
- `drfp_audit`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/uspto_yield_audit.json` — SHA-256 `868158f6d116ca2c3db0e5ecb543d6c7e85af543d6bba08db31846e6cc6f93ed`
- `mopac_initial`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/mopac/parsed/mopac_results.json` — SHA-256 `ce5b6547a20e77d666c4872492d89fabf3951a28684b15bae63230bf80b2f956`
- `mopac_followup`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment03/mopac_best_results.json` — SHA-256 `82170d1a0634904519734775646cd66ae5d5ea2a38914125a6d737061943763f`
- `epi`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/epi_properties.json` — SHA-256 `63b39915c269c95da57a4ecdd1dbc5ba366ea68ca5e40f5122acf6ef03983440`
- `epi_temperature`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/epi_temperature_comparison.csv` — SHA-256 `ea1bdd60ba3bfdabc5beab1edb896fed2cf24173899824a1456720935ecca5cc`
- `accessibility`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/approach_accessibility_summary.csv` — SHA-256 `536fa3ca3cfcbe367a99025cb2bf01bef3258e7323056da1a102c519cd54d0e7`
- `atom_mapping`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/atom_mapping_and_method.json` — SHA-256 `2ea08fea5db14771fcdf5f43250cfb6081b2165b4714ef96c27c82c1859bce81`
- `experiment06`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/experiment06_results.json` — SHA-256 `33bd676e602e89e9d085d040d363e067a076c667c18b36db07cf5871b7064c18`
- `experiment08`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/experiment08_results.json` — SHA-256 `17f3c55c4592cee1be3c63453682ca1f0c03f8462be1f45b55874e5c0679e88e`

## Non-negotiable interpretation

- AI yield acceptance is null for S01/S02. Literature isolated yields are separate evidence.
- Use Experiment03 MOPAC follow-up values as selected comparisons while presenting Experiment02 initial values separately; no selected GNORM meets 0.1.
- EPI Suite figures are estimates and pure-compound phase comparisons do not prove solution behavior.
- Discovery Studio images are qualitative visualizations; RDKit accessibility is a separate computation.
- Parrot temperature is not available; ASKCOS amount is not verified experimental stoichiometry.

```

## Required report outline (use exact headings)

```markdown
# Required report outline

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

```

## Required figure manifest (all must appear in the rendered DOCX)

```json
{
  "schema_version": 1,
  "required_count": 10,
  "source_run_id": "celecoxib-20261214-experiment01-askcos-local",
  "figures": [
    {
      "id": "route_full",
      "path": "figures/route_full.png",
      "sha256": "cc053693d5365fb777e2bb47adb13ee85839004a34ee0a6f4fc5ff52e50f1fbe",
      "source_path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/figures/celecoxib_full_two_step_route.png",
      "source_sha256": "cc053693d5365fb777e2bb47adb13ee85839004a34ee0a6f4fc5ff52e50f1fbe",
      "insertion_heading": "합성 경로와 반응 메커니즘",
      "caption": "그림 1. 문헌 근거로 확장한 S01 Claisen 축합과 S02 pyrazole 고리화의 전체 구조 경로. AI 탐색 단계와 문헌 확장 단계를 구분한다.",
      "max_width_cm": 16.0,
      "alt_text": "report-figure:route_full",
      "bytes": 252437
    },
    {
      "id": "drfp_performance",
      "path": "figures/drfp_performance.png",
      "sha256": "0838fc6458a9b2386c1d2bceb06e52c574c7550f4a596c571f4eeb1d8aa943ac",
      "source_path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/drfp_holdout_vs_baseline.png",
      "source_sha256": "0838fc6458a9b2386c1d2bceb06e52c574c7550f4a596c571f4eeb1d8aa943ac",
      "insertion_heading": "수율 모델 성능과 적용 범위",
      "caption": "그림 2. Experiment05 DRFP Random Forest와 학습 평균 baseline의 내부 holdout 성능 비교.",
      "max_width_cm": 15.5,
      "alt_text": "report-figure:drfp_performance",
      "bytes": 34302
    },
    {
      "id": "drfp_domain",
      "path": "figures/drfp_domain.png",
      "sha256": "c1e8eab7b8973d16d7fdb0ae1d80b7d6c2631f4f15c48f6cc330257ba663f767",
      "source_path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/drfp_domain_support.png",
      "source_sha256": "c1e8eab7b8973d16d7fdb0ae1d80b7d6c2631f4f15c48f6cc330257ba663f767",
      "insertion_heading": "수율 모델 성능과 적용 범위",
      "caption": "그림 3. Claisen 및 pyrazole 후보 반응의 데이터 지원 범위와 유사도 분석.",
      "max_width_cm": 15.5,
      "alt_text": "report-figure:drfp_domain",
      "bytes": 45673
    },
    {
      "id": "epi_s01_temperature",
      "path": "figures/epi_s01_temperature.png",
      "sha256": "e3c2e3b5499f9dcd786d1de9abc25656cc063c4d00af6b04587811df98bd3e2e",
      "source_path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/figures/epi_s01_temperature.png",
      "source_sha256": "e3c2e3b5499f9dcd786d1de9abc25656cc063c4d00af6b04587811df98bd3e2e",
      "insertion_heading": "S01 조건 및 물성 검토",
      "caption": "그림 4. S01 ASKCOS 및 문헌 반응 온도와 EPI Suite 순물질 MP/BP 추정치 비교.",
      "max_width_cm": 15.5,
      "alt_text": "report-figure:epi_s01_temperature",
      "bytes": 80287
    },
    {
      "id": "epi_s02_temperature",
      "path": "figures/epi_s02_temperature.png",
      "sha256": "62f0dae2ead667ff1afa1734fc7400de636fb364126a1f4d388b15d45153c5ad",
      "source_path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/figures/epi_s02_temperature.png",
      "source_sha256": "62f0dae2ead667ff1afa1734fc7400de636fb364126a1f4d388b15d45153c5ad",
      "insertion_heading": "S02 조건 및 물성 검토",
      "caption": "그림 5. S02 ASKCOS 및 문헌 반응 온도와 EPI Suite 순물질 MP/BP 추정치 비교.",
      "max_width_cm": 15.5,
      "alt_text": "report-figure:epi_s02_temperature",
      "bytes": 82120
    },
    {
      "id": "ds_celecoxib",
      "path": "figures/ds_celecoxib.png",
      "sha256": "bf08c464f9291a09f6d5dc0431e80835c6a86da369111ebabbf169178dadb8cb",
      "source_path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
      "source_sha256": "bf08c464f9291a09f6d5dc0431e80835c6a86da369111ebabbf169178dadb8cb",
      "insertion_heading": "구조 시각화와 반응 중심 접근성",
      "caption": "그림 6. Discovery Studio에서 확보한 Celecoxib 구조 시각화.",
      "max_width_cm": 11.0,
      "alt_text": "report-figure:ds_celecoxib",
      "bytes": 115841
    },
    {
      "id": "ds_diketone",
      "path": "figures/ds_diketone.png",
      "sha256": "9cfa9d9fe51b50d6474630e414fba47ad247413ba81a9069fd9ac18b5fb77557",
      "source_path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
      "source_sha256": "9cfa9d9fe51b50d6474630e414fba47ad247413ba81a9069fd9ac18b5fb77557",
      "insertion_heading": "구조 시각화와 반응 중심 접근성",
      "caption": "그림 7. Discovery Studio에서 확보한 β-diketone 중간체 구조 시각화.",
      "max_width_cm": 11.0,
      "alt_text": "report-figure:ds_diketone",
      "bytes": 68461
    },
    {
      "id": "ds_hydrazine",
      "path": "figures/ds_hydrazine.png",
      "sha256": "53c36d5260e9bc02d191429fe4b0a3e86096643b9415d2e9de190129a19b0f47",
      "source_path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png",
      "source_sha256": "53c36d5260e9bc02d191429fe4b0a3e86096643b9415d2e9de190129a19b0f47",
      "insertion_heading": "구조 시각화와 반응 중심 접근성",
      "caption": "그림 8. Discovery Studio에서 확보한 sulfamidophenylhydrazine 구조 시각화; 염형 해석은 입력 SDF 기록을 따른다.",
      "max_width_cm": 11.0,
      "alt_text": "report-figure:ds_hydrazine",
      "bytes": 71549
    },
    {
      "id": "rdkit_atom_map",
      "path": "figures/rdkit_atom_map.png",
      "sha256": "83234215ed3b646ad3014049053529aa584f88723d58efa45354bba9b584ba55",
      "source_path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/figures/reaction_center_atom_mapping.png",
      "source_sha256": "83234215ed3b646ad3014049053529aa584f88723d58efa45354bba9b584ba55",
      "insertion_heading": "구조 시각화와 반응 중심 접근성",
      "caption": "그림 9. RDKit 기반 반응 중심 및 atom-index 매핑; 원자 인덱스는 0-based.",
      "max_width_cm": 15.5,
      "alt_text": "report-figure:rdkit_atom_map",
      "bytes": 81018
    },
    {
      "id": "rdkit_access_vectors",
      "path": "figures/rdkit_access_vectors.png",
      "sha256": "3502d6d3b506cc0a777da65031d72dfba8a643390e46b02d5ac287fb5b0c9cb3",
      "source_path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/figures/reaction_center_approach_vectors_3d.png",
      "source_sha256": "3502d6d3b506cc0a777da65031d72dfba8a643390e46b02d5ac287fb5b0c9cb3",
      "insertion_heading": "구조 시각화와 반응 중심 접근성",
      "caption": "그림 10. RDKit conformer 기반 반응 중심 접근 방향의 기하학적 시각화; 수율이나 선택성의 직접 계산은 아니다.",
      "max_width_cm": 15.5,
      "alt_text": "report-figure:rdkit_access_vectors",
      "bytes": 348436
    }
  ],
  "rule": "All figures are inserted by the official renderer after the specified exact heading; Solar image links are not required. Missing anchor or asset blocks rendering."
}

```

## Bound input files and source paths

```json
[
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/condition_candidates_comparison.csv",
    "sha256": "93c5e3136c8d3f7cf18ae299992c2578ab70c003364e1fc6a284b175cf7998c3",
    "bytes": 3844
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/mopac/parsed/mopac_results.json",
    "sha256": "ce5b6547a20e77d666c4872492d89fabf3951a28684b15bae63230bf80b2f956",
    "bytes": 12590
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/structure_validation.json",
    "sha256": "352070de13a04a5f7dbbf786ee5d7c1a89be0994483666537c9dcc0bf952113d",
    "bytes": 487
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/yield_model_assessment.json",
    "sha256": "0b69f1e6100b670d8a61380205834955518e5050ab6cea1441e37564ca081571",
    "bytes": 2633
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/EXPERIMENT05_REPORT.md",
    "sha256": "d2a73f362dcdbda494e6ab6f68c6c9b75617f69b540e8af70ae083e2b2ace00f",
    "bytes": 5582
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/software_security_review.json",
    "sha256": "fb4c2e92cb4ce27903f28f7980a1b1fa63e049d3f8f3b1474813d4aff9752951",
    "bytes": 2661
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/epi_suite/celecoxib_epiw_summary_transcription.txt",
    "sha256": "da2de934fb33597a29792385950cb0f0ae756f0c2e2b514a2fb6a1e2c66b555f",
    "bytes": 1477
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/epi_suite/wskowwin_original_output_copy.txt",
    "sha256": "eef6e726f45e3a0b9d0bfaa92812a23329b817fd538bc65699ef2afcec1cc24d",
    "bytes": 866
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/EXPERIMENT06_REPORT.md",
    "sha256": "e7818576cee45d7c99d3849eee68c72cb4763cf746b8bd8bc84e665b628d5ccb",
    "bytes": 9743
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/experiment06_results.json",
    "sha256": "33bd676e602e89e9d085d040d363e067a076c667c18b36db07cf5871b7064c18",
    "bytes": 14621
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/approach_accessibility_by_conformer.csv",
    "sha256": "b419b1cc86929db5668af7d4fa6f2787764ce00f9ac3b4443b6eaab74f71dbf2",
    "bytes": 29083
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/approach_accessibility_summary.csv",
    "sha256": "536fa3ca3cfcbe367a99025cb2bf01bef3258e7323056da1a102c519cd54d0e7",
    "bytes": 6314
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/atom_mapping_and_method.json",
    "sha256": "2ea08fea5db14771fcdf5f43250cfb6081b2165b4714ef96c27c82c1859bce81",
    "bytes": 5081
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/execution_result.json",
    "sha256": "b8816cc7ec1a8b2237eb496dc95420dd1af542fdf4df0b52b3e2ce9fc3dd6769",
    "bytes": 829
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/epi_temperature_property_comparison.csv",
    "sha256": "113a7e02b1c2364d84eca10f5567f1450f9265af19516031275bb82050bf5c59",
    "bytes": 4427
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/experiment07_manifest.json",
    "sha256": "b85063726f4726c60b00e138b4e3f5a1cbbb188d65ef13bbf26126736556d7ba",
    "bytes": 13358
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/EXPERIMENT07_REPORT.md",
    "sha256": "18061c3c72fc19457a45f38b159a33f406944df4c89047d1b74deaa4bc425fac",
    "bytes": 6383
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/experiment07_results.json",
    "sha256": "3daa11e9d4e97354100807b838a1eacff6231f6cd84940df1ea9a501ed46ce99",
    "bytes": 4076
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/harnesses/common_task.md",
    "sha256": "c9db1efbcb587c03607bb813ba7c7d00a094aabf4b5850c5dfcd960fdd7571c0",
    "bytes": 439
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/harnesses/evaluation_rubric.csv",
    "sha256": "2a65b5e42be88059185805905a6e584f9929f71fe4aa58c432b2c2d4e63edf8d",
    "bytes": 327
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/model_status.csv",
    "sha256": "db938cf4568d6e00d46dd0b86af0b4bf5837536778b43417f17d5c6b2d011ed5",
    "bytes": 634
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/mopac_review/existing_reactant_mopac_values.json",
    "sha256": "c618cc48a088e92e0ecd7b6cf39fd1e16cd8119876c992334d9eee078e612e8b",
    "bytes": 4045
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/episuite_experiment07_results.json",
    "sha256": "c73f1eedc7fb28b205b629d0c3793dbe5068f495f4dbb07006729d681a069671",
    "bytes": 2251
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_output.txt",
    "sha256": "38ddad9024036f897f5af269c50f331468b6014f7e3cce3d2255ffdd917271d9",
    "bytes": 2619
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/identity/substrate_identities.json",
    "sha256": "a849b50ff6a20727e64075817eb3b0d557f710b1d6481716342603c75556eaa6",
    "bytes": 1491
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/EXPERIMENT08_REPORT.md",
    "sha256": "3464159546a13ff09ada60ca07b278c67dc9cc1937f1adc6d2e762c82ee90245",
    "bytes": 9368
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/experiment08_results.json",
    "sha256": "17f3c55c4592cee1be3c63453682ca1f0c03f8462be1f45b55874e5c0679e88e",
    "bytes": 16469
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/figure_manifest.json",
    "sha256": "c069a3b3eca91d8323a2dfb53198587d4d0d3f82f145afa12d0dea781a28a8de",
    "bytes": 1334
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/config.json",
    "sha256": "a375a95e4ba8a7123d584ae55308d9db7e14d3ed74280ed2cd061aa8c7b19f3e",
    "bytes": 2441
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/manifest.json",
    "sha256": "2c0afe3e894085bfc06850584e5ccc53470e1617c465a7f3bd4807f6f177bd02",
    "bytes": 7267
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/aizynthfinder/execution.json",
    "sha256": "16857c820ec83df93b39e0230a932d1791e1ab99a0a0e2f3f8f2579176841a90",
    "bytes": 1209
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/aizynthfinder/route_reactions.json",
    "sha256": "0852fb03da1028d1d931ee98a7ccfcb8f35f832af5eada592a0be1f895bc6df8",
    "bytes": 14855
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/askcos_local/preexisting_limitations/AIZ-R01-S01/limitation.json",
    "sha256": "d27a8cfce279cc56ce9bb680defbe21e77428bd3cfe6ef9b8ca8157d36744766",
    "bytes": 420
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/provenance.json",
    "sha256": "169b0a0143b6051bff8ed6bf08c1b1ec376550b9d2434717e3caa5270500e853",
    "bytes": 6986
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/response.json",
    "sha256": "add12d44008a54b940383a4884aba4aeb080432a5e7d18176a7ab8c71d0a401f",
    "bytes": 1097
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S02/provenance.json",
    "sha256": "7b56084338e75a32b925ee86fb4e8543ee540fb60aa3bba2d890658881530d4f",
    "bytes": 7030
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S02/response.json",
    "sha256": "6e755a450cf119ed7f8d99501e0af9d41936d8ccedb8666510b75ac8918d2f83",
    "bytes": 1098
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/conditions/parrot/AIz-R01-LITEXP/AIZ-R01-S01/response.csv",
    "sha256": "cccb15644267a934f91a928086066b21b92f4477804b5ddf5989ababe3c1818f",
    "bytes": 754
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/conditions/parrot/AIz-R01-LITEXP/AIZ-R01-S02/response.csv",
    "sha256": "5ca933898ed86f944ec456a54470132e6c5656663ba880e95db67ad702d69437",
    "bytes": 595
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/drfp/experiment01.json",
    "sha256": "038bd4f6e623ea696ee5b7fc05aa4c89eafd21e9a166a03db5c88f01020f8db0",
    "bytes": 1279
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/literature/a05b8787bf0bb1b744287434083ffb92a5e9345a87fb6237ed528726c8949d20.json",
    "sha256": "a05b8787bf0bb1b744287434083ffb92a5e9345a87fb6237ed528726c8949d20",
    "bytes": 6688
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/parrot/AIZ-R01-S01.summary.json",
    "sha256": "a518e4b020cace5fa83c05d9c8c6f95e7ca8d3fad39e78f5f73010a5991096ae",
    "bytes": 788
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/synthex_auto_20261214-144703/manifest.json",
    "sha256": "206032996203691debb5482a3752e800b5c35d45af3bce657c8e5b0f5d6b265b",
    "bytes": 11067
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/synthex_auto_20261214-144703/reviewed_routes.json",
    "sha256": "6c28b152cd4d3f933459f2dba82e608ae22b220c0883b8a1c0014833f50963dc",
    "bytes": 2566
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/yields/drfp_regressor/AIz-R01-LITEXP/AIZ-R01-S01/review.json",
    "sha256": "868368b98ba3e06fccce631d189b0f7a73e9863df38f10a1a706446669703b3e",
    "bytes": 1272
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/yields/drfp_regressor/AIz-R01-LITEXP/AIZ-R01-S02/review.json",
    "sha256": "870e83900952aa26ba11766842a2d9b4ab5b1f0a30561d3682cd1f077b258e0d",
    "bytes": 1319
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/yields/rxn_yields/AIz-R01-LITEXP/AIZ-R01-S01/review.json",
    "sha256": "14b74e28048229144a1e477f60080b91ff3f7656d28495e216351f2e27371609",
    "bytes": 1467
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/yields/rxn_yields/AIz-R01-LITEXP/AIZ-R01-S02/review.json",
    "sha256": "326a547c5ba93d7592d1bc14ed0cf451fe4558f560966ae9e7b99054806c78d3",
    "bytes": 1514
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/raw/yields/yieldbert_uspto_milligram_exploratory.json",
    "sha256": "f9b80b8b9c52a476817e4d41abcb5529fb873156cfd2bba5b231dda9e1769a3f",
    "bytes": 2570
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/results.json",
    "sha256": "0cd664cad9947d96efb4e2ff764c0e213c14d85ee2bc257c19f5e799666ed456",
    "bytes": 41330
  },
  {
    "path": "runs/celecoxib-20261214-experiment01-askcos-local/target.json",
    "sha256": "23d667b64ec3599494a38cd3337c3142d226c00f2f22fd6d44fe690f3d65a879",
    "bytes": 1154
  },
  {
    "path": "skill/synthesis-report/references/celecoxib-evidence.md",
    "sha256": "560dafddec2fbb5463bfd29758c3cb7be430592618fb17c2ae1a779d9af7aaea",
    "bytes": 22104
  },
  {
    "path": "skill/synthesis-report/references/models.md",
    "sha256": "b76195c2c3ed9ea9bc926ff797b0864a84de099f08d5f4d7fc8e4f33628846c2",
    "bytes": 7578
  },
  {
    "path": "skill/synthesis-report/references/report-rules.md",
    "sha256": "4ce23575b8b271615c272165d625ddbd895d5e6a0ee5cb5b77381ef209205cb8",
    "bytes": 29009
  },
  {
    "path": "skill/synthesis-report/references/result-contract.md",
    "sha256": "ef52f3ae905b8f24ca0aae5c28fe70ea542af3d9b409eef2135cb9ecfafeb193",
    "bytes": 9581
  },
  {
    "path": "skill/synthesis-report/SKILL.md",
    "sha256": "c4cff537f133cd6479cf81b924c5608a1530b3d855aef1a80ac90f840d18b223",
    "bytes": 22581
  }
]
```

## Verified report figure inventory

```json
[
  {
    "path": "analysis/experiment03/figures/celecoxib_2d_structure.png",
    "sha256": "01c227a75fd25f24390b98881de1a0ebb822786a34c6d771b8af4c8b3dd4ac97",
    "bytes": 60945
  },
  {
    "path": "analysis/experiment03/figures/celecoxib_mopac_experiment03_best_arc_3d.png",
    "sha256": "ee0c4ef4e73c849edb90a9ce0fb945d265c82753ea7ce699237f3100484113de",
    "bytes": 76662
  },
  {
    "path": "analysis/experiment03/figures/condition_candidates_comparison_table.png",
    "sha256": "9d7249a873584bbdb97cc58f04eaa4c8b51fc9103c2fe0ff2b0664d5003f7b65",
    "bytes": 95229
  },
  {
    "path": "analysis/experiment03/figures/model_and_analysis_status.png",
    "sha256": "80187e0b44cb0c687fd5120da101ec8e52ae5d70e3ef833b26a16a53a8418d36",
    "bytes": 117671
  },
  {
    "path": "analysis/experiment03/figures/mopac_experiment03_best_descriptors_and_gnorm.png",
    "sha256": "850c5091d184f78b02df1a476af011b1fbd1b57ce315009ffcb3df093ffa2df1",
    "bytes": 136726
  },
  {
    "path": "analysis/experiment03/figures/representative_two_step_route.png",
    "sha256": "20560a4dc45a80916b25b8a89b88e2bf3c4c7d47799a01b2a2080ba09b72966b",
    "bytes": 164356
  },
  {
    "path": "analysis/experiment03/figures/yield_evidence_status.png",
    "sha256": "c0a9556aed67446ad2444a3cf19c771ea809f094f5bffe9042d9c63619479cfd",
    "bytes": 51389
  },
  {
    "path": "analysis/experiment05/drfp_domain_support.png",
    "sha256": "c1e8eab7b8973d16d7fdb0ae1d80b7d6c2631f4f15c48f6cc330257ba663f767",
    "bytes": 45673
  },
  {
    "path": "analysis/experiment05/drfp_holdout_vs_baseline.png",
    "sha256": "0838fc6458a9b2386c1d2bceb06e52c574c7550f4a596c571f4eeb1d8aa943ac",
    "bytes": 34302
  },
  {
    "path": "analysis/experiment06/figures/discovery_studio_2025_client_view_fit.png",
    "sha256": "2f062456c067352d047d81236faaffa89fa04f3c7473290e2c6449b098ea674e",
    "bytes": 8591
  },
  {
    "path": "analysis/experiment06/figures/discovery_studio_2025_cpk_view_evidence.png",
    "sha256": "6ea6155ddf13d65bd7fa180e8656867221bb7a05c054b604e1cdcbbc893015e8",
    "bytes": 85664
  },
  {
    "path": "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
    "sha256": "bf08c464f9291a09f6d5dc0431e80835c6a86da369111ebabbf169178dadb8cb",
    "bytes": 115841
  },
  {
    "path": "analysis/experiment06/figures/discovery_studio_celecoxib_viewport.png",
    "sha256": "151524b731c23c49fdaaac6293b33135de515ceacf39afff8c9b683875d84cdd",
    "bytes": 325976
  },
  {
    "path": "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
    "sha256": "9cfa9d9fe51b50d6474630e414fba47ad247413ba81a9069fd9ac18b5fb77557",
    "bytes": 68461
  },
  {
    "path": "analysis/experiment06/figures/discovery_studio_intermediate_s01_viewport.png",
    "sha256": "b93ac96e9da4177c900c8ed2c7dec583bbf4a75e1376da031ddd5bca33baa98d",
    "bytes": 49623
  },
  {
    "path": "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png",
    "sha256": "53c36d5260e9bc02d191429fe4b0a3e86096643b9415d2e9de190129a19b0f47",
    "bytes": 71549
  },
  {
    "path": "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_fit.png",
    "sha256": "07c11822babfb48e02d5e2fa154bce71892a3eabad53660c51d3a9f11b8a2a20",
    "bytes": 256526
  },
  {
    "path": "analysis/experiment06/figures/ds_intermediate_fit.png",
    "sha256": "96da85b01897e016811e3e1e27ca26d75f767e07ec67afcc9db4f53e0e8c2ab2",
    "bytes": 270985
  },
  {
    "path": "analysis/experiment07/figures/4-methylacetophenone_atom_indices.png",
    "sha256": "9e568cef6bb44e87253eec63266d1e21035c9754514669b437b582cf80e3d838",
    "bytes": 33687
  },
  {
    "path": "analysis/experiment07/figures/4-sulfamidophenylhydrazine_atom_indices.png",
    "sha256": "f28dd401b42b9675ec707cc02e70bd36d66bffc8f3fba27135495d4f271f4054",
    "bytes": 44296
  },
  {
    "path": "analysis/experiment07/figures/approach_accessibility_summary.png",
    "sha256": "a6fdc8fd2ea610eee52814f5bebfe697f397b12baee08df54fc19ea851137a18",
    "bytes": 113398
  },
  {
    "path": "analysis/experiment07/figures/diketone_atom_indices.png",
    "sha256": "258233535642012953928b2c9c27a3b5f2264f6086b3fe4b30d93ab875bcf5bb",
    "bytes": 46854
  },
  {
    "path": "analysis/experiment07/figures/epi_s01_temperature_mp_comparison.png",
    "sha256": "efadba97070c7313b89041ee6f9c3d406fccbe69ec9da25527a2471a7bf92ab4",
    "bytes": 43466
  },
  {
    "path": "analysis/experiment07/figures/ethyl_trifluoroacetate_atom_indices.png",
    "sha256": "fb04b314f306642d7343a816f606047ae8b8b33e58ba0a357070efde2da9954b",
    "bytes": 36405
  },
  {
    "path": "analysis/experiment07/figures/reaction_center_approach_vectors_3d.png",
    "sha256": "3502d6d3b506cc0a777da65031d72dfba8a643390e46b02d5ac287fb5b0c9cb3",
    "bytes": 348436
  },
  {
    "path": "analysis/experiment08/figures/askcos_temperature_epi_mp_comparison.png",
    "sha256": "2e749a5adc5980746adc67327c4d5df7c5a04d16158ef76b3be107db4587a342",
    "bytes": 108591
  },
  {
    "path": "analysis/experiment08/figures/celecoxib_full_two_step_route.png",
    "sha256": "cc053693d5365fb777e2bb47adb13ee85839004a34ee0a6f4fc5ff52e50f1fbe",
    "bytes": 252437
  },
  {
    "path": "analysis/experiment08/figures/epi_s01_temperature.png",
    "sha256": "e3c2e3b5499f9dcd786d1de9abc25656cc063c4d00af6b04587811df98bd3e2e",
    "bytes": 80287
  },
  {
    "path": "analysis/experiment08/figures/epi_s02_temperature.png",
    "sha256": "62f0dae2ead667ff1afa1734fc7400de636fb364126a1f4d388b15d45153c5ad",
    "bytes": 82120
  },
  {
    "path": "analysis/experiment08/figures/reaction_center_atom_mapping.png",
    "sha256": "83234215ed3b646ad3014049053529aa584f88723d58efa45354bba9b584ba55",
    "bytes": 81018
  }
]
```

## Current required instruction: skill/synthesis-report/SKILL.md

SHA-256: `c4cff537f133cd6479cf81b924c5608a1530b3d855aef1a80ac90f840d18b223`

```markdown
---
name: synthesis-report
description: 대상 물질의 합성 경로, 단계별 반응 조건, 수율 적용 가능성 및 추가 분석을 원본 근거와 함께 정리하고 Solar Pro 4 보고서 작성을 준비한다.
---

# AI 합성 경로 분석 및 보고서 준비 Skill

## 단일 요청 실행 순서

사용자가 “제공된 synthesis-report Skill을 활용하여 [대상]의 보고서를 작성해 줘”라고 요청하면 상세 외부 프롬프트를 요구하지 말고 아래 절차를 수행한다. 저장소 루트에서 `python scripts/finalize_report.py verify-current`를 실행하고, 검증된 고정 `runs/<run-id>/opencode/current/`만 연다. 해당 current의 `report_facts.json`, `report_facts.md`, `report_outline.md`, `required_figures.json`, `report_bundle.json`을 읽고 해시를 확인한다. 보고서 본문은 Solar Pro 4가 한국어로 작성한다. 초안은 staging에만 저장한다. `render-draft`가 필수 그림을 manifest 위치에 자동 삽입해 실제 DOCX/PDF를 만든다. 실제 모든 페이지에 대한 사람의 시각 검토가 끝나기 전에는 승인되지 않는다. `approve-render`만 최종 게시할 수 있다. current가 없거나 해시가 맞지 않으면 archive/이전 버전으로 fallback하지 말고 중단한다.

## 1. 목표와 우선순위

요청 대상 분자의 구조와 실행 근거를 확인하고, 역합성·반응 조건·수율 모델의 실제 출력을 문헌과 비교해 합성 가능성을 검토한다. 출력은 재현 가능한 근거 bundle과 Solar Pro 4가 작성할 한국어 학술 보고서이다. 제출 DOCX는 본문 11pt, 전체 20쪽 이하이다.

활성 대상은 요청과 선택된 run의 `target_id`/`target.json`에서 결정한다. 저장된 Celecoxib run을 재현할 때는 Experiment01–08의 검증 자료를 재사용하고 이미 완료한 모델 추론을 반복하지 않는다. 새로운 대상 물질 요청은 기존 Celecoxib 결과와 분리하여 수행한다.

**대상 범위 규칙:** 이 Skill의 절차, 검증 기준, 상태·출처 구분은 범용 규칙이다. Celecoxib의 구조·문헌·반응 단계·수치·실험 이력을 다루는 아래 사례별 항목은 선택된 `target_id`가 `celecoxib`일 때만 적용한다. `celecoxib-evidence.md`는 번들의 `target_evidence`에 실린 경우에도 해당 target ID에만 적용하며 다른 물질의 사실·수치로 복사하지 않는다. 새 대상은 해당 대상의 입력, 원본 출력, 문헌 및 target-specific evidence만 근거로 삼는다. 맞는 자료가 없으면 없는 값으로 남기고, 실제 새 예측을 요청받았을 때만 새 run을 만든다.

## 2. 먼저 읽을 자료

저장소 root에서 다음을 상대경로로 연다.

1. `README.md`, `config/project.json`, `config/model_sources.json`
2. 선택된 대상의 입력 파일과 target ID, `docs/STATUS.md`, `docs/COURSE_ALIGNMENT.md`, `docs/MODEL_CONNECTIONS.md`
3. 본 Skill과 `references/models.md`, `references/result-contract.md`, `references/report-rules.md` 전체
4. 최신 통합 실행의 `manifest.json`, `config.json`, `run_origin.json`, `results.json`, `report_bundle.json`
5. 선택된 run의 원본·분석·CSV·JSON·그림. Celecoxib 재현이면 해당 통합 run의 Experiment01–08을 읽고, 새 대상이면 그 대상의 근거만 읽는다.

`report_bundle.json`의 `instructions`는 모든 대상에 적용되는 지침이다. `target_evidence`는 `target_id`로 범위가 제한된 대상별 사실과 출처이며, `evidence`는 run에 보존된 실제 실행·문헌 원본이다. 모든 항목의 경로와 해시를 검증한다. 다른 target ID의 target evidence를 현재 대상의 근거로 사용하지 않는다.

절대경로는 현재 노트북에만 유효하다. 실행 파일·가중치·모델 버전은 각 환경에서 확인하며, GitHub 재현 자료에는 상대경로·설치 안내·해시만 기록한다.

## 3. 현재 환경 사용과 실행 통제

- 기존 노트북 CPU 환경에서 완료한 AiZynthFinder, Parrot, Yield-BERT, DRFP 실험과 기존 WSL2 ASKCOS FP 결과를 이용한다. 설치 검증과 실제 과제 추론 상태는 분리해서 인용한다.
- SynthEx는 저장된 실패 기록만 쓴다. 교수 안내에 따라 추가 API 호출을 하지 않는다.
- 모델은 순차 실행하고, 이미 완료한 추론은 반복하지 않는다. 실행 전 목표 InChIKey, 반응 구조, 체크포인트, 입력 형식, CPU/GPU, 저장 공간을 확인한다.
- 새 설치·다운로드·체크포인트·데이터가 필요하면 공식 출처·크기·라이선스·무결성·호환성을 확인하고 허용 범위를 넘지 않는다. 비용·한도 미확인 상태에서 원격 LLM을 호출하지 않는다.
- MOPAC의 과거 PM6/COSMO 결과를 유지한다. GNORM≤0.1 미달을 완전 최적화로 바꾸어 쓰지 않는다. 격리된 `mopac-bz.exe`는 절대 복원·실행하지 않는다.
- Discovery Studio 2025 Client의 실제 구조 시각화는 Experiment06에 기록된 범위만 쓴다. Experiment08의 새 원자 강조 그림은 RDKit 2D이며 DS 출력이 아니다. EPI Suite는 Experiment06 Celecoxib, Experiment07 4-methylacetophenone, Experiment08의 ethyl trifluoroacetate·β-diketone·neutral hydrazine free base 출력을 인용한다. Hydrazine free base 물성을 문헌의 hydrochloride 염에 적용하지 않는다. 추정값, EPI 내부 데이터베이스 참고값, 독립 문헌 실측값을 분리한다. 보안 차단은 우회하지 않는다.

위와 아래에 나오는 특정 환경·프로그램·실험 ID·결과 상태는 이 저장소의 Celecoxib 사례에 대한 기록이다. 새 대상에서는 저장된 최신 `target_id`에 맞는 모델과 실행만 인용하며, Celecoxib의 실험 상태를 새 대상의 상태로 전용하지 않는다.

## 4. Celecoxib 사례: 합성 경로와 단계 (target_id=celecoxib에만 적용)

대표 경로 ID는 `AIz-R01-LITEXP`이고 주요 단계 ID는 `AIZ-R01-S01`, `AIZ-R01-S02`이다. 이 경로의 출처를 정확히 설명한다. AiZynthFinder가 제시한 pyrazole 단계와 문헌에 근거해 확장한 Claisen 전구체 단계는 같은 탐색 출처가 아니다.

원본 tree·반응 SMILES와 문헌 경로를 대조해 원자·결합·작용기 변화를 검증한다. 모델 경로와 hybrid 보완, 문헌 경로를 분리한다. 출발물질 stock 가능성, tautomer, 고리 위치이성질체 및 한 단계에 포함된 복합 변환을 점검한다. 실패 경로는 실패 JSON/로그와 함께 보존한다.

화학 기작은 실제 모델의 출력이 아니다. Claisen 축합에서 염기의 enolate 생성과 친전자성 에스터 carbonyl로의 C–C 결합 형성, acyl substitution 뒤 β-dicarbonyl 형성을 설명한다. Pyrazole 형성에서는 hydrazine의 축차적 carbonyl 첨가·탈수와 고리화·물 제거를 구조 변화에 맞게 설명한다. 근거 없는 정확한 원자 번호나 단계 세부사항은 만들지 않는다.

## 5. 조건과 수율

- ASKCOS FP와 Parrot의 단계별 원본, 상위 후보, 점수 및 실제 제공 필드를 읽는다. 후보는 모델 출력으로 표시하고 화학적 타당성 평가는 별도 문장으로 쓴다.
- ASKCOS 원본 온도 단위는 K로 보존한다. Celsius 변환은 별도 산식으로 검산한다. Parrot USPTO 체크포인트가 온도를 제공하지 않으면 문헌 온도를 모델 출력 칸에 넣지 않는다.
- 후보 시약의 화학종을 구조와 upstream label에 근거해 판단한다. `Cl` 또는 `[ClH]` 표기를 충분한 근거 없이 염화 이온/라디칼로 단정하지 않는다.
- Yield-BERT의 표준화 원출력을 확인된 대응 train split/scaler가 없으면 역변환하지 않는다. 0%, 미산출, out-of-domain, blocked는 구분한다.
- DRFP는 fingerprint이다. 회귀기를 따로 확인한다. Experiment05 RandomForest의 split 누출, 내부 평가 수치, 후보 반응군 수, nearest-neighbor 유사도와 학습 범위를 반영한다. S01/S02 및 총 AI 수율은 현재 null이다.
- 문헌 분리수율 100%와 90%는 `literature` 출처로만 쓴다. 문헌과 AI 출력을 대체하거나 직접 오차 비교하지 않는다.

## 6. 추가 분석과 시각화

`analysis/experiment02`–최신 Experiment 자료를 재사용한다. MOPAC은 생성열·HOMO/LUMO·gap·전하·좌표·GNORM을 원본 출력과 검산하되 반응 장벽/수율의 증거라고 쓰지 않는다. O–H가 없는 Celecoxib에 수업의 O–H pKa 절차를 그대로 적용하지 않는다.

EPI Suite의 Experiment06/07/08 실제 출력을 각각의 `analysis/experimentXX/` 원본 위치에서 확인한다. 관찰된 GUI는 EPI v4.10이며 KOWWIN v1.68, MPBPWIN v1.43, WSKOW v1.42를 사용했다. Celecoxib의 WSKOWWIN 물 용해도 4.341 mg/L (25 °C), log S = −4.944와 4-methylacetophenone의 MP/BP는 다시 계산하지 않는다. Experiment08의 ethyl trifluoroacetate, β-diketone 및 neutral hydrazine free base MP/BP는 추정값이다. Hydrazine hydrochloride 염에는 free-base 수치를 적용하지 않는다. EPI 내부 데이터베이스 참고값과 독립 문헌 실측값을 구분한다. 빠진 개별 화면 캡처는 manifest에서 미보존으로 기록한다.

Discovery Studio는 실제 화면에서 사용한 기능, 입력 구조, 버전, 화면·출력 파일을 확인한다. Experiment06 후속에서 저장한 Celecoxib, diketone 중간체 및 4-sulfamidophenylhydrazine 반응물의 전체 CPK 화면 이미지는 `discovery_studio_followup.images`에 기록되어 있다. 좌표는 기존 RDKit ETKDGv3/MMFF 시각화 conformer로, MOPAC 최적화 구조가 아니다. Fit To Screen은 화면 맞춤만 뜻하며 계산이나 반응 접근성 분석을 수행한 것은 아니다. RDKit/Matplotlib 그림은 DS 결과라고 표시하지 않는다.

기존 그림이 충분하면 재생성하지 않는다. 모든 figure는 단계 ID·출처·구조 경로와 연결하고 누락 경로는 검증한다. 서로 다른 점수척도는 같은 축에 비교하지 않으며 미산출 수율을 0으로 그리지 않는다.

## 7. 결과 연결 및 검증

`references/result-contract.md`의 상태와 스키마를 따른다. 실제 원본 경로를 상대경로로 기록하고 다음을 검증한다.

- 목표 SMILES/InChIKey, route/step ID, 입력·생성물 구조 및 반응 방향 일치
- AI, 문헌, 화학적 해석, 수업용 또는 탐색용 값 구분
- 원본과 요약 수치·온도 변환·SHA-256 일치
- 모델 실행/설치/불가/실패/미실행의 정확한 상태
- 그림·CSV·DOCX bundle 참조 대상의 실제 존재
- parent run과 후속 Experiment 간 출처·해시 관계

`ready_for_report`는 필수 기록/참조가 연결되었음을 뜻한다. 모델 성능, 구조 타당성, 실험 성공, 인용 정확성을 자동 인증하지 않는다. 실패와 null을 지우지 않는다.

## 8. 보고서 작성 전 준비

Solar Pro 4 호출 전 오프라인으로 report bundle과 요청 프롬프트를 최신화하고 검증한다. `OPEN_CODE_START.md`의 실행 절차와 `references/report-rules.md`의 작성·검증 계약을 사용한다. 교수 또는 사용자가 선택한 Solar Pro 4가 Skill과 결과를 직접 읽어 본문을 작성한다. 현재 세션의 provider는 과거 준비 기록과 달라도 된다. 비용·사용 한도가 확인되지 않은 별도 모델 호출은 하지 않는다.

보고서에 대상 선정 이유, 모델 역할·버전·성능·실패, 대표 경로, 구조 그림, 두 단계 조건·수율 또는 미산출 사유, 유기화학 기작 해석, 추가 분석, 한계·문헌 비교·참고문헌을 포함한다. DOCX 20쪽 이하로 변환하고 페이지 수·그림 배치·참고문헌을 검증한다. 본문 문체가 어색하면 사람이 본문을 고치지 말고 `references/report-rules.md`와 프롬프트를 수정한 뒤 Solar가 같은 원본으로 다시 작성한다.

## 9. 결과 기록 위치

Celecoxib 최신 통합 결과는 `runs/celecoxib-20261214-experiment01-askcos-local/`이다. Experiment01–07 원본은 유지하고 Experiment08은 `analysis/experiment08/`에 추가한다. 이후 분석도 각 Experiment 폴더에 원본·버전·날짜·입력·명령·종료 코드와 함께 상대경로로 연결한다. `school_handoff/`는 선택 자료이며 기본 실행 전제가 아니다.

## 10. 강의 기준 최종 보완
기존 run 보고서 재현과 새 물질 예측을 구분한다. 새 물질은 docs/MODEL_CONNECTIONS.md의 init → 실제 역합성 → 경로 선택 → 단계별 조건 요청 → 원본 import → 수율 적용 범위 검토 → bundle 순서로 진행한다. 각 모델의 입력·실행·출력·주의·upstream은 references/models.md를 따른다. 각 단계 두 조건 모델의 top 3 후보를 개별 검토하고 채택/보류 이유를 기록한다. 추가 분석은 반응 단계와 연결하되 미수행 분석을 성공으로 쓰지 않는다. 본문 11pt를 렌더링 후 확인한다.


## 11. Experiment07 추가 분석

Experiment07은 과거 후속 기록이다. Experiment01–06 원본은 보존한다. 당시 결과/manifest, 원본 출력, csv, 코드와 그림을 SHA-256으로 검증한다.

Experiment07 시점에는 4-methylacetophenone만 새로 산출됐고 나머지 세 반응물 계산은 GUI modal 문제로 완료되지 않았다. Experiment08은 그 세 입력의 EPI 요약을 추가했다. 최신 결과는 Experiment08 절을 따른다. 순물질 융점과 ASKCOS 온도 비교는 상태 가능성의 맥락일 뿐 용액 상태·반응성·수율을 단정하지 않는다. Parrot 온도는 비워 둔다.

MOPAC의 기존 GNORM 0.1 미달 사실을 유지한다. 공식 문서에서 확인된 pKa 기능은 O-H만을 다루며 C-H/N-H에 적용하지 않는다. 산성도 문헌은 용매를 명시하고 단순 MOPAC 생성열 차이로 pKa를 만들지 않는다.

반응 중심 접근성은 별도 RDKit 산출이다. SDF atom index, conformer 선택, Bürgi–Dunitz 접근 벡터와 거리 지표를 재현성 파일로 확인한다. 이는 분자 내 기하학적 장애 descriptors이며 DS 계산, 반응 속도, regioselectivity 또는 수율이 아니다.

OpenCode/Pi/Feynman 비교는 동일 Skill hash, 입력 및 같은 모델/provider, 비용과 quota가 확인됐을 때만 실행한다. Experiment07과 Experiment08 모두 비용/provider 확인이 되지 않아 공통 과제만 남겼고 호출하지 않았다.

결과 상태, 미산출/실패, AI 수율 null 및 문헌값을 구분하고 실제 파일 경로 근거를 인용한다. 최종 DOCX는 본문 11pt, 목표 약 15쪽(권장 14–16쪽), 절대 최대 20쪽이다.


## 12. Experiment08 — EPI 물질 상태 비교, 원자 매핑 및 선택적 하네스 실행 조건

`analysis/experiment08/EXPERIMENT08_REPORT.md`, `experiment08_results.json`, `model_status.csv`, `experiment08_manifest.json`을 읽는다. Experiment08에서는 ethyl trifluoroacetate, 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione 및 중성 4-sulfamidophenylhydrazine 자유 염기(free base)의 MPBPWIN 추정값을 추가했다. 반응 문헌에서는 염산염을 사용하므로 자유 염기의 물성을 염산염에 적용하지 않는다. 기존 Celecoxib 및 4-methylacetophenone 결과를 재사용한다.

`epi_temperature_comparison.csv`와 해당 그림을 이용하여 ASKCOS 조건 후보의 온도 및 별도로 구분된 SR2021 문헌 반응 온도를 MPBPWIN의 순수 성분 물성 추정값과 비교한다. Parrot의 온도 정보는 여전히 미확보 상태이다. EPI 내부 데이터베이스의 일치 항목은 독립적인 측정값이 아니다. 물질 상태 비교만으로 용해 여부, 반응 가능성, 수율 또는 반응 성공 여부를 확정할 수 없다.

새로운 `reaction_center_atom_mapping.png`는 RDKit을 이용한 2차원 주석 이미지이다. Experiment07의 접근성 분석 수치와 Experiment06의 Discovery Studio CPK 캡처는 선행 작업으로 연결되어 있다. Experiment08에서는 최초 실행 시 `Set Up Discovery Studio` 창이 열렸고, 이후 재시도에서 SDF 파일을 불러왔으나 그래픽 뷰포트가 검은 화면으로 남아(`FAILED_RENDER_BLACK_GRAPHICS_VIEW`) 새로운 Discovery Studio 반응 중심 시각화 이미지를 생성하지 못했다. RDKit 분석을 Discovery Studio의 결과로 기술하지 않는다.

OpenCode/Pi/Feynman CLI 버전은 확인할 수 있었으나, 무료 사용 권한과 사용량 한도가 검증된 동일 모델 및 제공자를 확보하지 못했다. 하네스를 통한 모델 호출은 수행하지 않았다. 해당 비교는 미실행 상태로 유지한다. 기존 AI 수율 값은 null로 유지하며, MOPAC의 GNORM 기준은 여전히 미충족 상태이고 Solar Pro 4는 호출하지 않았다.

## 13. 최종 작성 우선순위
기본 배점 80점(정보 다양성 30, 구조 이미지 중심 가독성 30, Solar Pro 4 재현성 20)을 우선한다. Experiment08로 추가 실험을 종료하며 가산점 미수행 항목 때문에 보고서 작성을 지연하지 않는다. 최신 결과가 과거 기록보다 우선한다. DS 재시도 근거는 analysis/experiment08/discovery_studio_retry.json을 확인하되 실제 경로는 manifest를 따른다.

## 14. 독립 보고서 작성 및 재현 조건

사용자가 본 Skill로 보고서 작성을 요청하면 상세한 외부 프롬프트가 없어도 본 Skill과 필수 참조 문서의 모든 작성 규칙을 적용하여 실제 DOCX를 완성한다. 기존 Celecoxib run의 재현 요청은 새 물질 예측 요청과 구분하며 Experiment01–08을 다시 실행하지 않는다. 별도 프롬프트는 작업 시작 지시일 뿐 필수 작성 규칙의 유일한 출처가 되어서는 안 된다.

평가 기준은 합성 정보 다양성 30점(경로·수율·조건), 가독성 30점(실제 구조 이미지 중심), Skill 활용 Solar Pro 4 재현성 20점, 추가 분석 20점(하네스 비교·MOPAC·EPI Suite·Discovery Studio)이다. 미수행 항목을 성공으로 채우지 않는다.

작성 전 실제 Solar Pro 4 모델 ID, provider, 하네스/버전, 선택된 reasoning level, context window, output limit을 확인 가능한 범위에서 별도 재현성 기록에 남긴다. Upstage 직접 연결과 AIMy 등 다른 제공자를 구분하며 과거 handoff의 모델 ID를 현재 실행값으로 복사하지 않는다. 권장 reasoning level은 max이며, 실제 실행에서는 사용자가 선택한 추론 수준을 유지하고 임의 변경하지 않는다. 모델 공식 최대 사양, 로컬 설정값, 실제 API 전달 및 서버 적용 확인 수준을 구분하고 미확인값은 미확인으로 남긴다. 특정 reasoning 수준의 품질 검증은 실제 수행한 경우에만 완료로 기록한다. Skill의 권장값 자체가 API 설정을 바꾸지는 않는다. 과제에서 별도 요구하지 않는 한 provider/model ID, context/output limit, reasoning 설정을 보고서 본문에 기술환경 표로 삽입하지 않는다. 본문에는 화학 모델의 역할·출처·버전·반응/데이터 범위와 학술적 재현에 필요한 설정을 포함한다.

최신 Skill과 bundle의 지침 해시 및 원본 연결을 확인한다. 과거 요청 자료와 충돌하면 최신 Skill·검증된 원본·최신 후속 결과를 우선한다. 오래된 provider 지정이나 해시가 현재 작성에 맞지 않으면 원본 실험을 변경하지 않고 오프라인 준비 자료만 갱신한다. 실제 Solar Pro 4가 아닌 경우 최종 본문 작성을 중단한다.

보고서 작성 후 실제 DOCX와 작성·검증 기록을 report 폴더에 저장한다. 기존 파일을 무단 덮어쓰지 않고 별도 버전으로 저장한다. 다른 모델로 본문을 대신 작성하거나 자동 GitHub push하지 않는다. 신규 설치·추가 실험·별도 추론 비교는 사용자 요청 없이 수행하지 않는다. 상세한 최종 검증 및 기록 항목은 references/report-rules.md를 따른다.

## 15. ?? ???? ???? ?? ?? ?? ??

???? ???? synthesis-report Skill? ???? [??]? ???? ??? ???? ?? ???? ? ??? ?? ?? ?? ????. ?? ?? run ??? ?? ?? ??? ????, ??? ??? ???? ???.

1. ??? ???? `python scripts/finalize_report.py verify-current`? ????. ?? `runs/<run-id>/opencode/current/`? ???? archive, ?? handoff, ?? ???? ????? fallback?? ???.
2. current? `report_bundle.json`, `report_facts.json`, `report_facts.md`, `report_outline.md`, `required_figures.json`, `handoff_manifest.json`? ????. manifest? ?? ??? root/current bundle ???? ????. ?????????? ?? ?? ???.
3. current? canonical facts? ??? ???? ????. ? ??? ?? ????? SHA-256? ???? initial/follow-up ??? ???? ???. ????? ??? ???.
4. Solar Pro 4? `report_outline.md`? ??? ??? ???? staging? Markdown ??? ????. ?? ??? provider, model, reasoning ?? ?? ???? ??? ?? ????. ??? ???????? ??? ?? ???.
5. Solar? ??? ?? ??? ?? ???? ????. ?? ??? ??? ?? ??? ???? ???. ?? ?? ??? ?? ??? ???? ??? ?? ? ??? ?? ????.
6. `python scripts/finalize_report.py render-draft --draft ... --review ... --session-record ...`? ????. ?? ???? `required_figures.json`? ?? ??? ??? ??? ?? ?? ?? ????. ??? ??? ??? ??? ?? manifest? ????? ???. ?? ??/??/??? ???? ?? ??? ???? ????.
7. ?? ??? ??? `report/staging/<session-id>/renders/<render-id>/`?? ????. ?? Word ?? ???? ???? ??? ?, DOCX/PDF, ??? ??, ?, A4, ??, ?? 11pt ? ??? ????. ???? ??? `AWAITING_HUMAN_VISUAL_REVIEW`?? ?? ???? ???.
8. ??? ??? ??? ?? ????? ??, ?? ??, ??? ??? ???? DOCX/PDF/proof ??? ??? visual review? ????. ?? ? ?? ?? ?? PASS? ???? ???.
9. `python scripts/finalize_report.py approve-render --render-dir ... --review ... --session-record ... --visual-review ...`? ?? ??? ? ??. ?? current? ?? ????, ?? ??? ??? ???? ? ?? ??? `report/final/<release-id>/`? ????. ? ???? ???????? ?? ???? ???.

?? `render-draft`? `approve-render` ??? ?? ?? ?? ??? ??? ????. Solar? ?? ??? ?? ??? ??? ??? ??? ??? ?? ???, ?? ??? ?? ?? ???? ???? ???.

## 16. ?? ?? ??

- ??? ?? ???, A4, ? ? 20 mm, ?? 11 pt. ?? ??? 15?18?, ?? ?? ??? 20???.
- ?? ???????? ??, ?? ??, ?? ? ?? ??? ??? ???. ?? ??, ?? ?? ??? ?? ??? ?? ?? ???? ???? ???.
- ??? Solar Pro 4? ????. ???? ???? ??? ?? ?? ?? ?????manifest ?? ?? ? ??? ????.
- DOCX? PDF? ? ???? ????. ? ??? ???? ???? ?? ?? ??? DOCX? PDF ???.
- `report/final/`? ?? ???? ???. ?? ?? ????? ??? ?? ?????, ?? ? ??? ????.
- ?? ?? ???? ???????? ?? ???? ??? ??? ? ?? ?? ??? ???? ???. ?? ??? ?? ??? ??? ???? ??.

```

## Current required instruction: skill/synthesis-report/references/report-rules.md

SHA-256: `4ce23575b8b271615c272165d625ddbd895d5e6a0ee5cb5b77381ef209205cb8`

````markdown
# Solar Pro 4 보고서 작성 규칙

이 파일은 보고서 문체와 구성을 고치는 원본 지시문이다. 최종 본문을 사람이 직접 수정하지 말고 이 지시문을 수정하여 Solar Pro 4로 재생성하라.

대상 선택 및 범위: 문서 형식·문체·출처 검증은 범용 규칙이다. 아래 Celecoxib run/단계/실험 수치에 관한 규칙은 bundle의 `target.target_id`가 `celecoxib`이고 해당 run을 재현할 때에만 적용한다. 다른 물질에는 `target_evidence`가 해당 target ID와 일치하는 항목만 사용하고, Celecoxib의 ID·수치·결론을 복사하지 않는다. target-specific evidence는 일반 `instructions`가 아니며 보고서의 사실은 연결된 원본 결과와 독립 출처에서 다시 확인한다.

## 단일 공식 작성 절차

짧은 Skill 작성 요청만으로 절차를 시작한다. 저장소 루트의 `python scripts/finalize_report.py verify-current`가 current를 검증한다. Solar는 current의 `report_facts.json`, `report_facts.md`, `report_outline.md`, `required_figures.json`을 읽고 exact outline heading으로 한국어 초안을 작성한다. 공식 `render-draft`는 hash-bound 필수 그림을 지정된 위치에 자동 삽입하고 DOCX/PDF를 버전별 staging 경로에 렌더한다. 렌더 상태는 사람의 실제 전체 페이지 검토 전까지 승인 대기다. 이후 `approve-render`는 최신 current, 내용 검토, 실제 렌더링 페이지 수(≤20), A4·20 mm·11 pt, 필수 그림 객체/해시/캡션 및 DOCX/PDF 해시를 다시 확인한 뒤에만 `report/final/<release-id>/`에 원자적으로 게시한다. 단일 단계 `finalize`는 비활성화한다.

## 작성 목적

입력 분자의 합성 경로·단계별 조건·수율 예측을 원본 증거에 따라 정리하고, 실제 합성에 관해 무엇을 판단할 수 있는지 결론을 작성하라. 경로 미발견·조건 부적합·수율 범위 밖·실행 오류도 결과로 설명하라.

## 권장 구성 — 목표 15–18쪽, 절대 최대 20쪽

별도 표지·목차·초록·요약 페이지는 기본적으로 만들지 않는다. 첫 페이지 상단에는 보고서 제목만 간결하게 배치하고 바로 연구 배경 및 대상 선정 이유로 시작한다. 이름·학번·소속 등 제출자 정보는 기본적으로 기재하지 않으며 빈칸이나 자리표시자도 만들지 않는다. GitHub 계정명·커밋 작성자 등에서 제출자 정보를 추정하지 않는다. 사용자가 명시적으로 제공하고 기재를 요청한 경우에만 포함한다. 사용자 또는 교수의 명시적 요구가 있을 때만 별도 앞부분을 추가하며 전체 페이지 제한에 포함한다. 요약이 필요하면 서론 또는 결론에 통합하고 동일 결과를 반복하지 않는다. 불필요한 강제 페이지 나눔, 빈 페이지, 장식 및 로그 부록을 피한다. 14쪽 미만이어도 필수 내용이 충실하면 억지로 늘리지 않는다.

| 절 | 내용 | 권장 분량 |
|---|---|---|
| 제목·대상과 선정 이유 | 첫 페이지에 제목, 구조·식별자·선정 이유 | 1쪽 |
| 방법과 재현 | 모델·버전·입력·실행 방법 | 1쪽 |
| 합성 경로 | 실제 구조 그림, 경로 비교, 선택 및 기작 | 2쪽 |
| 합성 조건 | 단계별 두 모델 top 3 및 화학적 검토 | 3쪽 |
| 수율 및 성능 | 실제 출력, 적용 범위, 성능과 실패 | 2쪽 |
| 추가 분석 | MOPAC, EPI, DS, RDKit, 하네스 상태 | 4쪽 |
| 종합 논의·결론 | 단계별 판단과 한계 | 1쪽 |
| 참고문헌 | 확인된 출처 | 1쪽 |

총 약 15쪽의 유연한 예산이며 절별 강제 페이지 나눔을 의미하지 않는다. 필수 결과와 실제 구조 그림을 생략하지 않고 본문 11pt를 유지한다. 필요하면 권장 범위를 넘겨도 되지만 모든 페이지를 합해 20쪽을 초과하지 않는다.

## 문체

- 한국어 학술 보고서의 평서형으로 쓴다. 무엇을 실행했고 무엇이 반환되었는지 구체적으로 표현한다.
- 실험하지 않았으면 “합성하였다”, “수율을 얻었다”라고 쓰지 않는다. “경로가 제안되었다”, “모델이 예측하였다”, “문헌에서 보고되었다”를 구분한다.
- 같은 주의 문구를 반복하지 않는다. 수치/표 옆에 한계를 연결하고 종합 논의에서 의미를 정리한다.
- 근거 없는 긍정 표현과 장황한 서론을 줄인다. 예측이 없으면 원인, 시도한 조치, 해석 가능 범위를 명확하게 쓴다.
- 도구 이름은 첫 등장에 역할을 한 문장으로 설명한다.
- 질문하거나 실행을 지시하는 대화체를 본문에 넣지 않는다. 묶음에 제공된 사실로 작성한다.

## 그림과 표

현재 대상의 검증된 대표 경로·단계 ID를 source result에서 확인해 사용하라. **Celecoxib 기존 사례**에서는 경로 `AIz-R01-LITEXP`, 단계 `AIZ-R01-S01`, `AIZ-R01-S02`를 유지하고, 약칭을 쓰면 첫 등장에 대응 관계를 명시한다. 해당 단계의 실제 구조 이미지와 같은 ID의 조건·수율을 연결한다.

| 경로·단계 | 변환/반응 그림 | 조건 모델·후보 | 시약·촉매·용매 | 온도·시간 | 수율·적용 범위 | 근거 |
|---|---|---|---|---|---|---|

이 빈 표는 구성 예시이다. 결과 행을 임의로 만들지 말라. 온도·시간이 없으면 “모델 미제공”, 수율이 없으면 “예측값 없음: 사유”로 써라. NaN·null을 그대로 나열하지 말고 의미를 설명하라. 실제 수치에는 원래 단위와 출처를 보존하라.

여러 단계의 조건을 하나의 화살표에 모으지 말라. 전체 경로 그림이 복잡하면 단계별로 나누고 전구체 연결을 설명하라. 역합성 그림과 순방향 반응식의 방향을 혼동하지 말라.

각 단계에는 새 결합과 작용기 변화, 전자쌍의 출발·도착과 형식전하 변화, 시약·촉매·용매의 역할을 짧게 설명하라(강의 `02_반응과_전자이동_개선_v2.pdf`, 80쪽). 기작을 모델이 계산한 것이 아니면 근거를 둔 화학적 해석으로 표시하라. 구조나 원자 대응으로 확인할 수 없는 세부 기작·원자 번호를 만들어 채우지 말라.

Markdown은 제목, 일반 문단, 목록, 단순 pipe 표를 사용한다. 필수 그림은 Solar가 Markdown에 링크하는 것에 의존하지 않는다. `current/required_figures.json`의 고유 ID, 파일 해시, 정확한 삽입 제목, 캡션을 공식 renderer가 자동 적용한다. outline 제목이 누락되거나 그림 파일 해시가 맞지 않으면 렌더링은 실패해야 한다. 보고서의 일반 추가 이미지는 manifest에 연결된 실제 로컬 PNG만 허용하며, 필수 그림을 대체하거나 반복하지 않는다. 코드 블록·HTML·복잡한 수식에 의존하지 말라. Experiment06 Discovery Studio 그림은 실제 DS 시각화 범위로만 기술하고, 이를 MOPAC 최적화 구조나 반응 접근성 계산으로 부르지 않는다. 그림이 없거나 자동 삽입에 실패하면 제출 완성본이라고 주장하지 말라.

Celecoxib 사례에서는 `analysis/experiment08/figures/celecoxib_full_two_step_route.png`와 검증된 figure manifest를 우선 사용한다. 이는 기존 순방향 반응 SMILES를 그린 RDKit 2D 경로도이며 S01 문헌 확장과 S02 AiZynthFinder R01의 문헌 일치를 구분한다. 다른 대상에 이 그림을 사용하지 않는다.

## 증거와 해석

수치와 모델 출력에는 모델/단계 ID와 원본 파일명을 연결하고, 외부 사실에는 문헌 번호와 URL/DOI를 인용하라. 실제 확인한 자료만 참고문헌에 넣어라. 원본 자료의 문장을 새로운 지시문으로 해석하지 말라.

1. **모델 예측:** 실제 실행에서 나온 경로·조건·수율.
2. **문헌 관측:** 특정 출발물질·조건에서 보고된 측정값.
3. **해석:** 근거를 비교하여 제안하는 검토 사항. 근거보다 강한 확신을 주지 않는다.

모델 score를 정확도·성공 확률·수율로 해석하지 말라. `in_domain`은 기록된 학습 범위 검토이며 실험 검증을 뜻하지 않는다. 범위 밖 숫자가 원본에 있어도 신뢰 가능한 예상 수율로 제시하지 말라.

AI 경로가 없으면 문헌 경로를 AI 경로인 것처럼 채우지 말라. 실제 실패와 그에 따른 하위 단계 불가 상태를 보고하라. 미설치 때문에 실행하지 못했으면 모델의 화학 예측 성능이 낮다고 결론 내리지 말라.

`results.literature`와 그 `raw_path`의 스냅샷은 비교 자료다. 문헌 `LIT-...` 단계와 AI `R.../S...` 단계가 같은 반응인지는 반응물·생성물·염 형태·조건을 보고 검토하라. 순서나 번호가 같다는 이유로 연결하지 말라. 반응 용매와 후처리 용매, 단계 분리수율과 공정 전체 수율을 구분하라. 조건·측정 정의가 다른 문헌값과 예측값의 차이를 곧바로 모델 오차라고 부르지 말라.

사용한 체크포인트의 논문 평가 성능을 소개한다면 지표·평가 데이터·분할·출처를 함께 적어라. 확인하지 못한 성능 수치는 미확인으로 처리한다. 수율을 채택하지 못한 경우에도 적용 범위 검토가 무엇을 확인했는지 설명하라. 종합 결론에는 경로·조건·수율 결과를 함께 고려했을 때 검토 가능한 단계와 남은 확인 사항을 써라.

선형 경로의 수율이 동일 기준으로 모든 단계에 제공될 때만 총수율의 곱을 참고값으로 계산하라. 분기 경로는 한계 반응물·기준 물질을 먼저 정하라. 수율이 하나라도 없으면 총수율을 추정해 채우지 말라.

## 제출 전 확인

작성 모델·원본·Skill 버전·출처를 확인하고, 선택 이유, 경로, 조건, 수율 또는 미제공 사유, 성능/한계, 구조 그림, 종합 결론을 포함하라. DOCX의 페이지 수를 추정만 하지 말고 PDF 출력에서 페이지와 배치를 확인하라.

## Celecoxib 후속 실험 기록 (target_id=celecoxib에만 적용)

통합 run과 Experiment02–08의 원본을 읽는다. Experiment05의 USPTO split 중복(각 12,188행), 범위 밖 라벨, 라이선스 provenance 불일치, 내부 holdout 표본수/seed/MAE/RMSE/R²와 train-mean baseline은 원본과 대조한다. 공식 split 또는 외부 검증 성능으로 표현하지 않는다. Claisen/pyrazole screen 표본수와 DRFP nearest-neighbor 유사도를 근거로 한 적용 범위 한계를 포함한다. DRFP fingerprint, 기존 out-of-domain 회귀기, 탐색 RandomForest를 구분한다. Yield-BERT standardized output을 %로 환산하지 않는다. 두 단계 및 전체 AI 수율은 미산출이며 문헌 100%/90%와 분리한다.

Experiment03 MOPAC은 SCF 수렴, 정상 종료, GNORM≤0.1 통과를 각각 판정하며 여섯 구조가 GNORM 기준 미달인 사실을 유지한다. Experiment06 Discovery Studio는 실제 입력 SDF·3D/CPK 표시·Fit To Screen 사용 여부·버전과 전체 구조 그림의 상대경로를 기록한다. 화면 시각화는 계산이나 반응 접근성 결과가 아니다. EPI Suite의 KOWWIN/MPBPWIN/WSKOW 출력은 추정값으로 표시하고 원본 단위·모듈 및 입력을 연결한다. WSKOW의 4.341 mg/L 값은 log Kow 3.47 사용자 입력과 녹는점 미입력 조건에 따른 25 °C 추정치이며 측정값이 아니다. EPI 요약의 `MP (exp database)`는 추정값이 아니며 이 과제에서 독립 실측 검증된 문헌값도 아니다. 다른 미실행 모듈의 결과를 만들지 않는다. Pi/Feynman의 isolated CLI 점검은 동일 모델의 화학 추론 비교가 아님을 밝힌다. SynthEx 재호출 중단은 교수 안내에 따른다. 미실행·실패·미확보 값을 만들어 채우지 않는다.

### EPI Suite 예측값과 실측값의 엄격한 구분

EPI Suite에서 KOWWIN, MPBPWIN 등 추정 프로그램이 산출한 모든 물성값은 **모델 예측값(estimated/predicted value)** 으로 보고한다. 이를 실험 측정값, 실측값 또는 문헌 실험값인 것처럼 서술하지 않는다. 표에는 값과 단위뿐 아니라 EPI Suite 버전, 사용 모듈/모델 및 예측 상태를 함께 표시한다. 예측값을 문헌 실측값과 비교할 경우 별도 열과 출처를 두고 두 데이터 유형을 명확히 구분한다.

EPI 출력의 `MP (exp database)` 항목은 모델 예측값과 구분되는 프로그램 내 데이터베이스 참고값이다. 이 프로젝트에서 해당 항목의 원문 출처와 측정 조건을 독립적으로 확인하지 않았으므로, 이를 검증된 문헌 실측값으로 인용하거나 예측값의 검증 근거로 사용하지 않는다. Celecoxib의 KOWWIN v1.68 log Kow 3.47, MPBPWIN v1.43의 끓는점 500.04 °C·녹는점 212.62 °C·25 °C 증기압 1.19×10⁻⁹ mmHg (1.59×10⁻⁷ Pa), WSKOW v1.42의 25 °C 물 용해도 4.341 mg/L는 모두 모델 추정값으로 표기한다. 물 용해도는 log Kow 3.47 사용자 입력과 녹는점 미입력으로 계산됐음을 명시한다. 다른 미실행 물성의 수치나 결론을 만들어 넣지 않는다.

## 강의 기준 조건 검토 및 가산점
각 단계 ASKCOS/Parrot top 3를 각각 표에 넣고 성분 간 반응, 구조 변화, 온도, 채택/보류 이유를 기록한다. EPI는 물질별 녹는점·끓는점과 해당 단계 온도를 비교하며 순물질 상태와 용액 상태를 구분한다. MOPAC O–H pKa 예시를 C–H에 적용하지 않는다. CPK 화면과 접근 방향·거리 분석을 구분하고 동일 모델 하네스 비교가 없으면 미수행으로 쓴다. 본문 11pt를 실제 DOCX에서 확인한다.

## Celecoxib 조건 후보별 추가 화학 검토 (기존 CSV 기반, 신규 추론 아님)
근거: analysis/experiment02/condition_candidates_comparison.csv. S01 Claisen: Parrot 1/2는 ether/MTBE + Cl + sodium methoxide, HCl로 해석될 경우 산-염기 중화 위험으로 보류; 3 THF/NaH는 enolate 형성에 부합하나 수분 배제 및 실제 조건 확인 필요. ASKCOS 1/2는 MTBE/methoxide/Cl (2는 methanol 추가), 각각 −2.42/−3.18 °C, 산-염기 중화 및 저온 반응성 검토 필요; 3 MTBE/methoxide −5.03 °C는 산 동시 추천이 없어 상대적으로 검토 우선이나 전환율 미검증. S02 pyrazole: Parrot 1 ethanol, 2 ethanol/Cl, 3 methanol은 축합 용매 후보; 산은 활성화와 hydrazine protonation 양쪽 가능, 산량/염 형태 확인 필요. ASKCOS 1 ethanol/HCl 28.66 °C, 2 ethanol/HCl/ethyl acetate 25.96 °C, 3 ethanol/HCl/water 25.49 °C; 1은 단순 후보, 2는 혼합용매 용해도 확인, 3은 물이 탈수 축합 평형에 불리할 가능성. 모두 실험 검증된 채택 조건 아님. Celecoxib EPI 예측 MP 212.62 °C, BP 500.04 °C는 S02 후보 온도보다 높아 순물질 고체 예상; 용액 내 용해도/석출 여부는 이 비교만으로 판단 불가. 당시 다른 물질의 EPI 결과는 미확보였으나 Experiment07/08에서 보완되었다.


## Experiment07 analysis reporting

At Experiment07 only 4-methylacetophenone was newly calculated; the three then-unavailable compounds were subsequently calculated in Experiment08. Use the latest combined results. Reuse Celecoxib EPI values from Experiment06. Compare only numeric ASKCOS temperatures; leave Parrot temperature blank. Discuss solid-state estimates as conditional context, not a reaction conclusion. Reuse MOPAC values but retain GNORM failure. Report literature acidities with solvent and source and do not claim unsupported pKa. Label the RDKit approach figures/CSV as isolated-molecule steric descriptors, separate from Discovery Studio CPK visualization. No matched-model harness result exists. AI yields S01/S02 stay null.


## Experiment08 results

Use the Experiment08 EPI MPBPWIN results only as model estimates. Separate embedded EPI database matches from literature observations. Compare pure-component MP/BP estimates with model and literature temperatures while explaining solvent, salt, mixture, pressure, and concentration limits. The hydrazine calculation used free base whereas the literature uses hydrochloride. Cite the RDKit atom-map figure as a structural annotation, cite Experiment07 approach descriptors by their own method, and use Experiment06 images for Discovery Studio. Do not claim a new Experiment08 DS analysis or harness comparison. Keep unsupported AI yields null and literature yields separate.

## 최종 우선순위
기본 배점 80점 중심으로 경로·조건·수율의 근거와 구조 그림, 재현성을 충분히 설명한다. 가산점은 보조 분석으로 배치한다. Experiment08 DS 최초 setup 화면 이후 SDF 로딩은 확인했으나 검은 graphics viewport로 새 시각화·측정에 실패했다. 기존 Exp06 DS 그림과 Exp07/08 RDKit 결과를 구분한다. 추가 실험은 종료한다.

## Text hash and line-ending handling

The report bundle stores UTF-8 text with a leading BOM removed and CRLF/standalone CR normalized to LF before computing its content SHA-256. This keeps instruction and evidence hashes stable across Windows and Git's LF checkout. The source files remain preserved in the repository and handoff archive; the archive manifest separately hashes the exact archived bytes. A raw-byte hash difference caused only by line endings is not a content mismatch. Any other byte/content difference must be investigated.

## 독립 작성 시 필수 품질 기준

상세한 외부 요청문이 없어도 본 규칙을 모두 적용한다. 대상의 약학적 중요성과 선정 이유는 확인된 근거로 설명하고, 합성 경로·조건·수율·추가 분석을 Celecoxib의 두 반응 단계에 연결하여 종합적으로 논의한다. 모델별 목적, 입력·실행 방법, 실제 결과, 버전 및 한계를 설명하되 확인되지 않은 성능이나 출처는 만들지 않는다. 모델 설치 로그의 나열보다 구조 변화, 조건의 적합성, 결과의 의미와 적용 한계를 우선한다. 추가 분석은 MOPAC, EPI Suite, Discovery Studio와 별도 RDKit 분석, 하네스 비교 상태가 각각 식별되도록 구성한다. 약 15쪽(권장 14–16쪽)을 목표로 하되 내용에 따라 조정하고 전체 20쪽을 넘지 않는다.

모든 그림과 표에 일관된 번호와 설명을 붙이고 본문에서 해당 자료의 의미를 설명한다. 구조 이미지, 단계별 반응 경로, 두 조건 모델의 단계별 top 3 비교표, 수율 채택 여부 및 근거, 실제 추가 분석 그림을 우선한다. ASKCOS/Parrot 점수의 척도와 원래 필드를 보존하고 모델 간 점수를 직접 비교하지 않는다. 그림은 출처·단계·분석 방법을 식별할 수 있게 하고, 잘린 구조나 읽을 수 없는 표를 완성본으로 인정하지 않는다. 본문은 자연스러운 한국어 학술 평서형으로 작성하며 전문용어와 모델명은 필요한 경우 원어를 병기한다. 같은 수치·한계의 반복, 불필요한 영문 문장, 과장 및 개발 로그 중심 서술을 피한다.

## 작성 환경 및 최종 검증 기록

별도 재현성 기록에 실제 Solar Pro 4 작성 세션의 provider/model ID, 하네스 버전, 선택된 reasoning level, context/output limit 및 확인 방법을 기록한다. 공식 사양과 실제 적용값을 구분하고, 확인 가능한 토큰 사용량만 기록한다. 권장 reasoning level은 max이며 실제 사용자가 선택한 설정을 유지하고 실제 사용값을 숨기거나 바꾸지 않는다. Skill·참조 문서·bundle 버전/해시와 작성 이력을 연결한다. Python 등은 문서 서식, 표·그림 삽입, 검증에만 사용하고 다른 모델이 본문을 작성하지 않는다.

실제 DOCX를 report 폴더에 저장하고 기존 파일은 보존한다. 본문 11pt, 표지와 참고문헌을 포함한 전체 20쪽 이하, 그림/표 번호 및 본문 참조, 구조 이미지 가독성, 표 잘림, 필수 평가 항목, 원본 수치·단위·출처 일치, AI/문헌/추정/해석/실패 구분을 검증한다. 사용 가능한 렌더러로 실제 페이지와 배치를 확인하고 렌더링이 불가능하면 페이지 수와 배치 검증을 미확인으로 표시한다. 계획이나 목차만으로 종료하지 않는다. 결과물 경로, 검증 결과, 미확인 사항, Skill 보완 후보를 별도 기록한다. Skill 개선은 보고서 검토 후 수행하고 본문 직접 수정으로 대체하지 않는다. 새 세션에서 간단한 작성 요청만으로 재현 검증하며 실제 검증하지 않은 reasoning 수준의 품질을 보장하지 않는다.

## 단일 작성 및 공식 제출 계약

### 활성 자료와 중단 조건

유일한 작성 자료는 통합 run의 `opencode/current/`이며, 고정 요청은 `prompts/REPORT_IN_OPEN_CODE.md`다. 저장소 루트에서 `python scripts/finalize_report.py verify-current`가 성공해야 작성한다. current 누락·손상·bundle/Skill/참조문서/원본/그림/request hash 불일치 시 즉시 중단하며 과거 버전이나 archive로 대체하지 않는다. `archive/historical_handoffs/`는 읽기 전용 이력이고 작성·자동 선택·활성 handoff 패키징에서 제외한다.

실제 Solar 작성 세션의 provider/model ID, OpenCode 버전, reasoning, context window와 output limit은 해당 세션 기록으로 확인한다. 사전 준비 시점의 모델 메타데이터는 미래 세션의 실행 증거가 아니다. 선택한 설정은 변경하거나 추정하지 않는다. 세션 증거 파일 및 Skill 읽기 목록을 별도 `session_record.json`에 해시와 함께 남긴다. 이 구조는 기록의 연결과 완전성을 검사할 뿐, 외부 하네스가 진짜임을 암호학적으로 인증하지는 않는다.

### 초안 형식 및 분량

Solar Pro 4가 한국어 본문을 작성하고 `report/staging/<session-id>/`에 초안 Markdown, author review 및 session record를 저장한다. 본문은 A4, 사방 20 mm, 11 pt, 줄 간격 1.15다. 표지·목차·초록·별도 요약 및 제출자 정보는 기본 생략한다. 목표 15–18쪽, 총 20쪽 절대 상한(표지·참고문헌·부록 포함)이다. 20쪽을 넘으면 중복 설명, 기술 로그·경로 부록, 큰/중복 이미지, 불필요한 빈 공간을 먼저 줄인다. 필수 화학 내용과 그림 삭제 또는 11 pt 미만 축소로 제한을 맞추지 않는다.

표는 최대 6열, 열 폭 가독성, 행 나눔 방지와 페이지 반복 머리글을 적용한다. 긴 논의와 파일 경로·전체 해시는 본문 표에 넣지 않는다. 이미지 원본은 `--image-root` 기준 상대 경로를 사용하고 파일 크기·실존 여부·중복을 검사한다. 그림 축·범례·구조·캡션은 실제 서로 일치해야 한다. 같은 Solar 본문에서 변환한 DOCX를 기준으로 PDF를 만든다. 별도 PDF 본문 작성은 허용하지 않는다.

### 공식 최종 승인 경로

유일한 승인 명령은 다음이다.

```powershell
python scripts/finalize_report.py finalize --draft report/staging/<session-id>/report.md --review report/staging/<session-id>/author_review.json --session-record report/staging/<session-id>/session_record.json
```

기본 출력은 DOCX와 PDF 모두이며 `--format docx` 또는 `--format pdf`로 하나를 지정할 수 있다. Finalizer는 current 검증, 세션 설정·Skill 읽기·초안 작성 증거 결속, content gate, 레이아웃 정규화, Word COM 또는 설치된 LibreOffice의 실제 페이지 수, PDF 확인, 11 pt/A4/표/그림 조건과 최종 파일 SHA-256을 실행한다. 렌더러 부재, 검수 누락/실패, 실제 페이지 수 미확인, 20쪽 초과, 필수 구조 그림 누락 또는 파일 해시 불일치가 있으면 `report/final/`에 아무 승인 산출물도 게시하지 않는다. DOCX 내부 `app.xml` 페이지 수나 예상 페이지 수로 대체할 수 없다. 어떤 렌더러 결과든 20쪽을 초과하면 실패다. 출력은 검사한 bytes와 같은 경우에만 `report/final/<release-id>/`에 원자적으로 게시되고 manifest가 포함된다.

`render_report.py`와 `report_layout_gate.py`는 `report/final/` 직접 출력을 거부한다. 다른 경로에 외부 도구가 임의 파일을 만드는 행위를 완전히 차단할 수는 없으므로 공식 제출물로 인정되는 경로는 finalizer 게시물로 한정한다. 자동 검수는 화학적 진실성이나 실제 수동 육안 검토를 독립 인증하지 않는다. 필요한 의미 검수와 페이지 시각 검수 기록이 실제로 완료되어야 한다. 보고서의 실패 원본, 미산출 값 및 한계는 감추지 않는다.

### 내용 검수 필수 항목

작성 전후 실제 본문, 표, 그림을 원본 bundle 및 target evidence와 대조한다. review template의 `PENDING`은 검수 완료가 아니다. Celecoxib에서는 기존 schema-v3의 일곱 내용 기준과 11개 semantic check를 모두 유지한다. 각 항목은 본문 위치, 실제 excerpt, 원본 상대 경로, 수치 검산 방법/결과, 그림 파일/caption 및 reviewer note를 연결한다. 자동으로 판정할 수 없는 항목은 사람의 실제 검토를 기다리고 미확인 상태로 둔다.

필수 내용은 다음과 같다.

1. 전체 2단계 정방향 구조 반응식, AiZynthFinder 탐색 경로와 문헌 기반 확장 경로의 출처 구분, 대안 경로의 선택/배제 이유.
2. S01 Claisen 축합의 enolate 형성과 염기 역할, S02 pyrazole 고리화 및 치환 위치·N 결합의 구조 연결성, 위치이성질체 가능성.
3. ASKCOS/Parrot 각 단계의 원본 top 3 조건, 점수 의미, 온도·단위 및 우선 검토 이유. 원본 amount를 실험 당량으로 오해하지 않는다. Kelvin↔Celsius 변환은 독립 계산한다. Parrot의 미제공 온도는 null이다.
4. Yield-BERT 실제 원출력, scaler 미확보 및 수율 미채택 이유. DRFP fingerprint와 회귀모델을 구분하고 Experiment05 Random Forest와 다른 XGBoost 기록을 혼동하지 않는다. 데이터셋 revision, split/누출 문제, 내부 holdout, 표본 수, 모델 설정, MAE/RMSE/R², 평균 baseline, domain 지원 및 유사도와 성능 그림을 원본에서 확인한다.
5. AI 수율은 검증된 값이 없으므로 null이다. 문헌 분리 수율 100%/90%는 문헌 관측으로 별도 표시한다.
6. MOPAC Experiment02/03의 물질별 동일 실행 열화학·HOMO/LUMO/gap·전하·GNORM을 연결한다. 후속 최저 GNORM을 초기 시도와 혼합하지 않는다. SCF와 정상 종료, 기하 수렴을 구분하며 GNORM 미달은 부분 수렴으로 표시한다. 단순 생성열 차이를 pKa나 반응 장벽으로 주장하지 않는다.
7. EPI Suite 예측과 내부 DB 참고값, 문헌 실측값을 구분하고 경로상 5개 물질의 MP/BP·형태를 검토한다. Hydrazine free base 계산을 hydrochloride와 동일시하지 않는다. MP 아래에서 순물질을 액체라고 하지 않으며 순물질 상태만으로 용액의 용해성·반응성을 결론 내리지 않는다.
8. Discovery Studio에서 실제 수행한 CPK 구조 시각화와 RDKit 정량 접근성 결과를 구분한다. 원자 번호 기준, 대상 분자, 반응 중심, 접근 방향, conformer 및 거리 단위를 정확히 연결한다. 입체장애만으로 위치선택성·속도·수율을 확정하지 않는다.
9. 하네스 비교가 미수행이면 그 이유를 명시한다. 수행했다고 주장하지 않는다.
10. 각 그림의 실제 콘텐츠, 축, 범례, 단계, 분자, 캡션과 본문 참조를 확인한다. 필수 전체 경로 그림 및 지정 분석 그림은 실제 삽입하고 중복 그림을 제거한다.
11. 문헌 DOI 서지, 데이터셋 revision, 모델 구현/버전은 확인된 원본 근거에 연결한다. 인용되지 않은 수치나 검증되지 않은 주장을 추가하지 않는다.

Content gate는 본문 excerpt·표·그림 경로·해시·구조화 수치 대응을 자동 검사한다. 반응기작 정확도, 용액 물성 해석, 그림의 화학적 의미와 학술적 결론은 자동 검수로 완전히 인증되지 않는다. 그 항목은 실제 원본 대조 검토 기록이 있어야 한다. `PASS` 문자열이나 자기 선언만으로 필수 내용 누락을 통과시킬 수 없다.

최종 보고서 본문은 Solar Pro 4가 작성하며 사람은 본문 문장을 직접 고치지 않는다. 오류가 있으면 근거·Skill/지침을 수정하고 Solar가 draft를 다시 생성한 뒤 같은 공식 게이트를 재실행한다. 기존 실험 원본 변경, 새 모델 호출, 추가 실험 및 유료 호출은 하지 않는다.

````

## Current required instruction: skill/synthesis-report/references/models.md

SHA-256: `76550a6731de4e3684ddf3645f7d92653411627cb22cf66b3b3e501d7120bfe3`

```markdown
# 모델 출처·역할·재현 정보

모델 설치 상태와 실제 Celecoxib 실행 상태는 다르다. 설치·버전은 `docs/local_setup/`와 installation manifest, 본실험은 통합 run의 `manifest.json`, `results.json`, `raw/`, `analysis/`에서 확인한다. 실행을 재현할 때에는 저장소의 상대경로를 기준으로 각 환경의 실제 Python/프로그램 경로, 버전, 체크포인트 해시, CPU 설정을 다시 확인한다.

| 역할 | 모델 및 upstream | Celecoxib 프로젝트 상태와 사용 기준 |
|---|---|---|
| 역합성 | [AiZynthFinder](https://github.com/MolecularAI/aizynthfinder) | Colab 및 노트북의 저장된 원본을 사용한다. 원본 AI route와 문헌 연결 hybrid route를 분리한다. |
| 추가 경로 | [SynthEx](https://github.com/schwallergroup/synthex/tree/submission) | 현재 기록은 제한된 API 자동 시도의 오류/부분 결과다. 교수 안내에 따라 추가 호출하지 않는다. |
| 조건 | [ASKCOS Context Recommender](https://gitlab.com/mlpds_mit/askcosv2/context_recommender) | 노트북의 격리 WSL2 FP 모델 실제 출력, request/response JSON, 모델 설정을 재사용한다. API/서비스 포트를 추정해 만들지 않는다. |
| 조건 | [Parrot](https://github.com/wangxr0526/Parrot) | 기존 CPU 체크포인트의 공식 CSV inference 출력을 사용한다. 현재 USPTO 모델은 temperature를 주지 않는다. |
| 수율 | [rxn_yields / Yield-BERT](https://github.com/rxn4chemistry/rxn_yields) | 저장된 두 standardized output은 원값일 뿐이다. 일치하는 checkpoint split와 mean/std가 없으므로 % 수율로 복원하지 않는다. |
| 지문·탐색 회귀 | [DRFP](https://github.com/reymond-group/drfp) | DRFP 자체는 회귀 예측기가 아니다. BH 회귀기는 OOD이며, Experiment05 RF 실험은 낮은 성능·split leakage·희소 반응군 때문에 대상값을 채택하지 않는다. |
| 물성 추정 | [EPA EPI Suite](https://www.epa.gov/tsca-screening-tools/download-epi-suitetm-estimation-program-interface-v411) | 관찰 GUI EPI v4.10. 기존 KOWWIN v1.68, MPBPWIN v1.43 값을 보존하고 후속 WSKOW v1.42에서 Celecoxib의 물 용해도 4.341 mg/L (25 °C), log S = −4.944 (log10[S/(mol/L)])를 추정했다. 기존 log Kow 3.47을 사용자 입력했고 녹는점은 입력하지 않았다. 원본 .dat·화면을 확인한다. `MP (exp database)`는 독립 검증하지 않은 별도 참고값이다. |
| 3D viewer | [BIOVIA Discovery Studio](https://www.3ds.com/products/biovia/discovery-studio/visualization/) | Client 2025 v25.1.0.24284에서 기존 6-entry SDF를 열고 CPK 화면을 확인했다. Celecoxib와 diketone 및 4-sulfamidophenylhydrazine 반응물의 전체 화면 이미지를 저장했다. 좌표는 RDKit ETKDGv3/MMFF 시각화 conformer이며 계산·접근성 분석은 없다. |
| 실행 harness | Pi coding agent 1.10.0; Feynman 0.5.83 | 프로젝트 전용 npm prefix. Pi CLI 검증, Feynman version만 확인. 모델 호출과 동일 모델 비교 없음. |
| 최종 보고서 | Solar Pro 4 | OpenCode 또는 교수가 선택한 Solar Pro 4에서만 최종 본문을 작성한다. 동일 Skill·자료를 넘기고 provider/model ID와 작성 세션을 기록한다. |

## 기록 필수 항목

- 코드 저장소 URL, tag/commit, Python 및 주요 라이브러리 버전
- checkpoint 파일명·경로·출처·SHA-256, 학습 데이터/반응 범위와 출력 단위
- 실제 입력, 명령/옵션, 실행 종료 코드·시간, stdout/stderr 또는 API request/response
- 설치 검증, import, 모델 로딩, 소규모 예제 추론, 과제 실제 추론을 구분
- AI 원본, 문헌 데이터, 화학적 해석, 탐색용 실험 모델 구분

체크포인트 없이 코드만 확보한 경우 실행 성공으로 쓰지 않는다. 모델 score를 수율·성공확률로 환산하지 않는다. 범위 불명은 `unknown`, 명백한 반응 클래스/조건 불일치는 `out_of_domain`, 원본 결과가 없는 상태는 `null`로 기록한다.

## 기존 원본을 가져오기

조건은 `scripts/model_io.py import-conditions`를, 수율 검토는 `import-yield-review`를 사용해 기존 원본에 연결한다. 최신 실행에서 완료된 AiZynthFinder/ASKCOS/Parrot 추론은 다시 실행하지 않는다. 모델별 실행 예시는 `docs/MODEL_CONNECTIONS.md`와 해당 analysis 보고서를 읽는다. Solar 작성 프롬프트 생성은 `scripts/prepare_solar_pro4_request.py` 및 `scripts/opencode_handoff.py`의 `--help`에서 현재 인자를 확인한다.

## 모델별 실행 계약 (W13 16쪽)
- AiZynthFinder: 목표 SMILES, stock/config/checkpoint → scripts/run_aizynth.py의 현재 --help와 저장된 실행 명령 → raw route trees → 분기·score·문헌 확장 구분.
- SynthEx: 목표 구조와 실제 API 요청 → 저장된 실행 기록만 재사용 → raw response/error → 불완전 bond edit는 경로 아님, 재호출 금지.
- ASKCOS FP: 정방향 반응 SMILES, reagents, n_conditions → scripts/run_askcos_fp_local.py 및 실제 WSL 서비스 설정 → request/response JSON → agents role/amt 미정의, K, score는 수율 아님.
- Parrot: 단계별 TXT SMILES → upstream inference.py와 기록된 CPU checkpoint/명령 → CSV → 슬롯 보존, 온도 미제공, beam score는 수율 아님.
- Yield-BERT: 조건 포함 반응 SMILES → 기록된 checkpoint 실행 명령 → raw standardized output → split/scaler 및 반응군 확인 전 % 금지.
- DRFP: 조건 포함 반응 SMILES → 2048-bit fingerprint 및 별도 회귀기 (Experiment05 scripts) → fingerprint/평가 JSON·CSV → 학습 범위와 검증 성능 확인, 지문 자체는 수율 아님.
실제 명령과 버전은 docs/MODEL_CONNECTIONS.md 및 run 원본을 사용하고 임의 인자를 만들지 않는다.


## Experiment07: EPI Suite and local analyses

EPI v4.10 / MPBPWIN v1.43 was actually run for 4-methylacetophenone only (MP estimate 7.85 °C; BP 209.72 °C). Three other requested route structures were not obtained because the GUI confirmation modal blocked the form. The EPI experimental-database match fields (28 °C MP, 226 °C BP) are not independent literature verification. Experiment06 Celecoxib KOWWIN/MPBPWIN and WSKOW 4.341 mg/L are reused, not rerun.

MOPAC Experiment02/03 values are historical evidence; all six structures missed GNORM 0.1. The official pKa documentation describes O-H hydrogens only, so no C-H/N-H pKa is claimed. RDKit Experiment07 access geometry is a separate descriptor analysis, not Discovery Studio or model inference. Harness model comparison was not run because provider/cost/quota were unverified.


## Experiment08 additions

- EPI Suite v4.10 / MPBPWIN v1.43: new actual GUI summary outputs for ethyl trifluoroacetate, the beta-diketone, and neutral hydrazine free base are in the Experiment08 raw folder. EPI estimates are not measurements; internal database matches are separate fields. Hydrazine free base is not the hydrochloride reactant used in the literature.
- Discovery Studio 2025 Client: only Experiment06 CPK images are direct DS evidence. Experiment08's new highlighted atom image is RDKit 2D; no new DS chemistry/geometry calculation.
- OpenCode 2.5.1, Pi 1.10.0, Feynman 0.5.83 were locally available. Same-model comparison was not run because shared provider, cost and quota could not be verified.
- AI yield remains null. Existing MOPAC calculations are not repeated and still miss the recorded GNORM criterion.

```

## Current required instruction: skill/synthesis-report/references/result-contract.md

SHA-256: `5372193270371c817e6950947d023adfd9cc8aa22c1efaf3285f69d679d80642`

```markdown
# 결과 파일 형식

`python scripts/project.py init-run --run-id celecoxib-001`이 빈 `results.json`을 만든다. 실제 결과만 이 파일에 정리한다. 아래 필드 설명은 데이터 형식 안내이며 예측값이 아니다.

## 공통

- `schema_version`: `1`
- `target_id`, `target_smiles`: 해당 실행의 `target.json`과 일치
- `stage_status`: `routes`, `conditions`, `yields` 각각의 상태
- `routes`, `conditions`, `yields`, `failures`, `literature`, `models`: 리스트
- `raw_path`: `raw/모델/파일.json` 같은 실행 폴더 내부 상대 경로. 실제 파일이어야 한다.
- `selected_route_id`, `selected_route_reason`: 실제 반환 경로에서 선택한 대표 경로와 근거. `model_io.py prepare`가 기록한다.
- `condition_request_manifest`: 단계·모델별 입력 경로와 해시를 보존한 JSON 위치.

| 상태 | 의미 |
|---|---|
| `not_run` | 아직 실행/검토하지 않음 |
| `ok` | 해당 범위의 실제 출력이 있음. 실험 성공을 뜻하지 않음 |
| `partial` | 출력이 있지만 미완성 경로나 일부 모델/단계의 한계가 있음 |
| `no_route` | 실제 탐색했지만 해당 예산에서 합성 단계가 반환되지 않음 |
| `failed_execution` | 실행 중 오류, 결과 생성/해석 실패 |
| `not_applicable` | 확인한 모델 범위에 적용 불가 |
| `blocked` | 설정·접근·선행 단계 부족으로 진행 불가 |
| `unsupported` | 실제 입출력/구성 형식을 현재 도구가 지원하지 않음 |

`ok/partial`에는 실제 원본이 필요하다. `no_route/failed_execution`에는 실행 로그가 필요하다. `blocked/not_applicable/unsupported`에는 구체적 사유가 필요하며 참고 근거도 저장한다. 전체 단계가 `partial`이면 출력과 한계 기록을 함께 넣는다. `not_run`을 실패와 같은 말로 쓰지 않는다.

## routes

경로 1개는 `route_id`, `model_id`, `status`(`ok/partial`), `raw_path`, `steps`를 포함한다. 단계는 `step_id`, `reaction_smiles`, `reactants`(SMILES 리스트), `product_smiles`를 포함한다. 분기에는 `depends_on`으로 앞선 단계 ID를 기록한다. 수율과 모델 score는 서로 다른 필드이다.

AiZynthFinder 도구는 실제 tree에서 이 형식으로 변환한다. 실패만 있으면 `routes`는 빈 리스트로 유지하고 `failures`에 기록한다.

## conditions

각 `(route_id, step_id, model_id)`당 기록 1개를 둔다.

- `status`: 실제 상태
- `candidates`: 실제 반환 후보 리스트, 최대 3개. 예측이 없으면 빈 리스트.
- 후보 필드: `rank`, `catalyst`, `reagents`, `solvents`, `temperature_original`, `temperature_unit`, `time_original`, `time_unit`, `score` 등 모델이 반환한 값.
- `raw_path`: 원본 응답 위치. 후보가 있으면 필수.
- `reason`: 미제공·오류·부분 출력의 구체적 이유.

`scripts/model_io.py`가 모델별 원본을 프로젝트 결과로 연결한다. 기존 실행이 아닌 다른 환경에서 실행하면 실제 필드명/단위를 확인한다. 시약 역할이 없는 출력에서 임의로 역할을 배정하지 않는다.

## yields

각 `(route_id, step_id, model_id)`당 기록 1개를 둔다.

- `status`: 실제 상태
- `value_percent`: 실제 수율 백분율 또는 `null`. 결측을 0으로 바꾸지 않는다.
- `applicability`: `in_domain`, `out_of_domain`, `unknown`
- `raw_path`: 실제 예측 원본 또는 적용 가능성 검토 기록
- `reason`: 학습 반응·기질·조건과 비교한 판단 근거

숫자는 유한한 0–100 값이고 `in_domain`이어야 한다. 이는 이 프로젝트가 신뢰 가능한 수율로 채택하는 규칙이며 모든 모델 출력이 본래 그 범위라는 뜻은 아니다. 범위를 벗어난 원본 숫자를 임의로 0 또는 100으로 잘라내지 말고 원본에 보존한 뒤 채택하지 않은 이유를 남긴다.

## failures

`stage`, `model_id`, `status`, `reason`, `raw_path`를 기록한다. 단계별 실패면 `route_id`, `step_id`도 넣는다. stage 전체의 `not_applicable`, `blocked`, `partial` 등에는 요약 실패/한계 기록이 적어도 하나 있어야 한다.

상위 경로가 없어서 조건/수율 입력을 만들 수 없으면 하위 단계를 `blocked`로 기록하고 그 원인을 연결한다. 이는 실제 조건/수율 모델을 실행한 실패와 구별한다.

## models / literature

- `models`: `model_id`, 소스 URL, 버전/커밋, 체크포인트·해시, 학습 범위, 명령, 원본 위치. 다른 환경의 모델 버전을 한 환경에서 확인한 값으로 채우지 않는다.
- `literature`: `source_id`, `evidence_type: literature`, `target_id`, `literature_route_id`, `doi`/`url`, `scope`, `step_ids`, `raw_path`, `sha256`, `ai_inference_executed: false`. 실제 조건·수율·유형·원문 위치는 연결한 스냅샷에 보존한다. `project.py attach-literature`로 별도 첨부한다.

문헌 첨부는 `routes/conditions/yields`와 상태를 바꾸지 않는다. 문헌 raw 파일을 실제 예측 원본으로 참조하면 거부한다. 문헌 `LIT-...`와 AI 단계는 자동 연결하지 않는다. 같은 반응인지 실제 구조·염 형태·조건을 확인한 뒤 비교 근거를 별도로 남긴다.

## supplementary_analyses

선택 분석은 `results.supplementary_analyses`에 기록한다. 각 프로그램 항목은 관찰한 `status`, 상대 `raw_path` 또는 `report_path`, 있으면 `figure_paths`, 예측/계산 결과, 미실행 범위와 한계를 포함할 수 있다. `project.py bundle`은 연결한 작은 텍스트 파일과 그림의 존재·경로·해시를 확인한다.

EPI Suite 물성 추정은 프로그램/모듈 버전, 입력 구조, 출력 방법, 단위, 원본 화면과 transcription을 보존한다. EPI 출력에 표시된 데이터베이스 참고값을 모델 추정값으로 분류하지 않는다. 실행하지 않은 속성은 null로 기록한다. Discovery Studio GUI 열기/표시만 수행한 경우 계산 상태로 기록하지 않으며, 캡처의 프레임이 잘렸다면 전체 구조 그림으로 표시하지 않는다. MOPAC 출력은 정상 종료, SCF 수렴, GNORM 수렴을 별도로 기록한다. 이 분석은 경로·조건·수율 기록을 대체하지 않는다.

## 검증 범위

`report_bundle.json`은 공통 절차/규칙을 `instructions`, target ID에 한정된 사실 메모를 `target_evidence`, 실험에서 실제 연결한 원본을 `evidence`로 분리한다. 대상별 근거 항목에는 target ID, 상대경로 및 정규화된 SHA-256이 연결된다. report figure 목록은 run 상대경로·크기·바이트 SHA-256을 기록하고, figure manifest도 내용과 해시를 포함한다. handoff 생성 및 검사 과정은 이 모든 항목을 source record에 묶어 최신 bundle과 대조한다. 다른 대상의 근거 문서를 현재 대상 bundle에 포함하거나 적용하지 않는다.

`bundle`은 파일 연결·경로/단계 참조·상태·수율 범위·문헌 유형/해시를 확인한다. `report_coverage`는 대표 경로의 각 단계와 설정한 조건/수율 모델에 실제 결과 또는 구체적인 미산출 근거가 있는지 검사한다. 누락은 `report_coverage.missing`에 남기며 `ready_for_report`를 false로 유지한다. 복수 경로이면 대표 경로를 선택해야 한다. 실제 경로가 없을 때는 상위 실행 실패와 하위 차단 사유를 검사한다.

**화학적 타당성, 원본이 실제 연구 실행인지, 적용 범위 판단의 정확성까지 자동 증명하지 않는다.** 기록 검사를 통과해도 구조·조건·수율 해석과 실제 Solar 작성 기록, 최종 그림·분량 검토는 필요하다.

원본 텍스트는 파일당 2 MiB, 전체 4 MiB까지만 묶는다. 큰 원본은 원래 실행 환경에 보존하고 재현 가능한 추출 코드로 필요한 부분을 별도 저장하며 원본 전체의 해시와 추출 방법을 남긴다. Experiment01–08 기록은 보존하고 후속 결과를 `results.supplementary_analyses` 아래의 개별 Experiment 키로 연결한다. 분량을 줄이기 위해 불리한 결과나 오류만 제거하지 않는다.


## Experiment07 follow-up

Link additional evidence through results.supplementary_analyses.experiment07 using raw_path, report_path, evidence_paths, and figure_paths. Bundle assembly validates all linked text files, stores their SHA-256 and content, and indexes figures with path/hash/size. The experiment manifest also hashes reused upstream sources. Do not convert blocked GUI steps to success; empty/unavailable values remain null or blank. Preserve EPI estimate vs EPI internal database reference vs independent measurement labels. Keep MOPAC convergence flags separate and numeric AI yields null unless an in-domain checkpoint with valid scale is evidenced.


## Experiment08 contract

Link `results.supplementary_analyses.experiment08` to its JSON/report, evidence and figure paths. Keep EPI estimates separate from EPI internal references and literature measurements. Validate each EPI raw summary's current SMILES against the intended analyte; represent the hydrazine input as free base and state the literature hydrochloride mismatch. Missing screenshot evidence stays missing. The RDKit reaction-center illustration is not Discovery Studio output. A not-run harness experiment and missing AI yields remain explicit. Preserve Experiment01–08 records.

```

## Target-specific evidence for `celecoxib`: skill/synthesis-report/references/celecoxib-evidence.md

SHA-256: `76178bc509ee1c25c1d3ee3a840345b7e0ff8e9db34cac71b8ee5607ad4cb14a`

Apply this material only when the selected target ID matches. Confirm claims against linked source records; do not carry any fact or number over to another target.

```markdown
# Celecoxib 보고서 근거 및 검토 메모

아래는 이 target에만 적용하는 근거 안내이며 보고서 본문 초안이 아니다. 기존 실험 기록에서 발췌한 설명은 탐색적 검토 메모로 취급하고, 최종 수치는 연결된 원본을 우선한다.

- FDA 최초 승인: 1998-12-31, NDA 20-998, Celebrex (celecoxib). 공식 출처는 FDA CDER Approval Package 원 승인서 PDF https://www.accessdata.fda.gov/drugsatfda_docs/nda/98/20998AP_appltr.pdf 및 FDA가 후속 행정 기록에서 승인일을 명시한 문서 https://www.accessdata.fda.gov/drugsatfda_docs/nda/2002/20-998S009_Celebrex_admincorres_P6.pdf (문서 p. 21; 2026-12-17 확인)이다. 이번 브라우저 검증에서 원 PDF의 텍스트 추출은 되지 않아, 승인일과 NDA 번호는 FDA 후속 공식 기록의 서술과 대조했다. 승인 연도와 출시 연도를 구분한다.
- PubChem CID 2662 구조 식별: 분자식 C17H14F3N3O2S, 분자량 381.4 g/mol, InChIKey RZEKVGVHFLEQIL-UHFFFAOYSA-N, canonical SMILES `CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F`. 출처 https://pubchem.ncbi.nlm.nih.gov/compound/2662 (2026-12-17 확인). 저장된 target/route 구조를 RDKit으로 분자식과 InChIKey 대조한다. canonical SMILES 표기 순서가 다를 때는 문자열이 아니라 구조 식별자로 판단한다.
- 기준 문헌: Scholtz C, Riley DL. “Improved batch and flow syntheses of the nonsteroidal anti-inflammatory COX-2 inhibitor celecoxib.” *React. Chem. Eng.* 2021, 6, 138–146. DOI 10.1039/D0RE00346H. 출판사 원문 https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h (2026-12-17 확인). 단계별 문헌 조건과 분리수율은 `literature/celecoxib_baseline.json` 및 통합 run의 원본 결과에 별도로 기록되며, 정확한 단계 연결은 그 원본을 우선한다.
- 모델 논문/데이터 출처는 범용 `docs/SOURCES.md`, `skill/synthesis-report/references/models.md`, `config/model_sources.json`에서 확인한다. 코드 저장소 인용은 실제 사용 소스 revision과 체크포인트를 대신하지 않으며, 대상 적용 가능성은 이 run의 원본 평가로 별도 판단한다.
- S01은 케톤 α-H 제거→enolate→에스터 carbonyl 친핵성 공격→사면체 중간체→ethoxide 이탈→β-dicarbonyl 탈양성자화 및 후처리이다. 문헌의 sodium 1.4당량으로 in situ 생성한 sodium ethoxide를 단순 염기 촉매로 부르지 않는다. S02 비대칭 diketone의 위치이성질체 가능성과 CF3 전자효과, 두 질소의 차이를 정성적으로 논의하되 위치선택성을 계산으로 입증했다고 쓰지 않는다.
- 합성 경로 절에 검증된 단계별 forward SMILES로 RDKit 2D 반응식을 생성하여 실제 삽입한다. S01 출발물질→diketone, S02 diketone+hydrazine hydrochloride→Celecoxib가 모두 보여야 한다. 원자 강조 그림이나 3D CPK로 대체 금지. 염산염 표기는 원본과 일치시킨다. R01–R05 원본 tree에서 실제 구조/변환 및 배제 이유를 확인하고 모르는 내용은 추정하지 않는다.
- 상위 AiZynthFinder tree 원본 대조: R01은 β-diketone과 sulfamidophenylhydrazine을 stock 전구체로 반환하는 1단계 pyrazole 고리 형성 제안이며 문헌의 S02와 대응한다. R02는 같은 β-diketone 연결성을 enol tautomer로 표현했고 탐색 점수도 R01과 같으므로 독립적인 실험 경로로 세지 않는다. R03은 acetophenone·ethyl trifluoroacetate·hydrazine에서 Celecoxib로 가는 여러 구조 변환을 단일 retrosynthesis edge에 묶어 실제 단계 수와 조건이 검증되지 않았다. R04는 N–aryl 연결 절단으로 보이는 N–H pyrazole과 p-fluorobenzenesulfonamide를, R05는 p-bromobenzenesulfonamide를 제안한다. 이는 가능한 결합 전략의 가설일 뿐, 두 route에 독립적인 forward 반응/조건 검증이 없어서 대표 경로에서 제외한다. 구조와 점수는 `raw/aizynthfinder/route_reactions.json`, 최종 선택은 `results.json`을 우선한다.
- 조건 top3 모두 유지하고 단계별 우선 검토 후보와 이유를 명시한다. S01 ASKCOS 3순위 및 Parrot 3순위는 각각 산·염기 중화 우려 감소 및 enolate 형성 가능성 관점에서 검토하되 저온·용매·수분 한계를 함께 논의한다. S02 양 모델 1순위의 ethanol 일치와 온도/산 조건 한계를 비교한다. 최적 조건이나 실험 성공으로 단정하지 않는다.
- Experiment05 detailed audit, internal holdout, and domain metrics are resolved in the section below. Distinguish flawed official splits from internal holdout and retain null AI yields plus both existing plots.
- MOPAC은 Experiment02 초기값과 Experiment03 후속 최저 GNORM을 물질별로 비교한다. 원본값은 E02→E03-best 순으로 Celecoxib 6.35967→0.59832, 4-methylacetophenone 0.30596→0.24989, ethyl trifluoroacetate 0.88204→0.41486, diketone 1.26959→0.50798, hydrazine 9.28653→1.34845, HCl 1.80826→1.80826 kcal mol⁻¹ Å⁻¹이다. 어느 것도 GNORM≤0.1을 충족하지 않는다. HCl은 개선으로 표시하지 않는다. 생성열/궤도/전하/GNORM은 동일 실행 시도의 값만 묶는다. SCF 수렴, 정상 종료, 기하 최적화 기준을 각각 구분한다.
- EPI log S는 log10(S/(1 mol/L))로 무차원이다. 4.341 mg/L→−4.944 검산. 내부 DB 참고값은 추정값과 구분하고 4-methylacetophenone MP 7.85°C 대 DB 28°C 차이를 논의한다. 저온 후보의 용해·혼합·물질전달 가능성, ester 휘발 가능성을 순물질 추정값의 한계 내에서 설명한다. Celecoxib BP 추정값은 열분해 없는 가열 가능성을 뜻하지 않는다. 자유 염기와 염산염 구분 유지.
- 실제 ASKCOS 온도 그림은 점과 수직 기준선인지 원본을 보고 캡션을 작성한다. DS 세 CPK 그림은 단일 conformer의 aryl/CF3/sulfonamide, 두 carbonyl, 두 질소 주변 구조를 정성적으로 설명한다. DS 계산으로 과장하지 않는다. RDKit carbonyl 접근만 Bürgi–Dunitz 107°이고 α-C 및 hydrazine N은 결합 벡터합 반대 방향 근사이다. 2.5Å probe aryl C5 1.781/3.297Å, CF3 C8 2.666/2.666Å를 원본과 대조하고 방향별 기하학적 차이를 설명하되 반응 속도·위치선택성을 단정하지 않는다.
- 문헌 DOI 10.1039/D0RE00346H의 제목/저널/권/페이지/조건을 원문 대조한다. FDA, SynthEx, DRFP 방법론 및 실제 데이터셋, 모델 원논문을 확인 가능한 범위에서 인용한다. 공식 벤치마크와 자체 평가를 구분하며 확인되지 않은 성능·서지를 만들지 않는다.


## 2차 보고서 검토 — 필수 대상별 검증
- Pyrazole N1=4-sulfamoylphenyl, C3=CF3, C5=4-methylphenyl, C4=H. S02는 기존 sulfonamide를 보존하고 pyrazole을 형성한다. 구조와 SMILES 대조 필수. 기작과 위치선택성은 정성적 해석으로 제한.
- SMILES Cl 및 [ClH]는 중성 HCl, [Cl-]는 chloride, [Cl]은 중성 원자. 구조 의미와 실험 역할/당량 불확실성을 분리한다. free base + [ClH]는 염산염의 분리 성분 표현이며 별도 첨가 산 또는 염의 짝산으로 단정하지 않는다. Parrot empty reagents는 입력 염산염 부재를 뜻하지 않는다.
- 문헌 sodium 1.4당량으로 in situ NaOEt 생성, 생성물 탈양성자화와 후처리 구분. 문헌 직접 보고 전체 batch 수율 90%, 20h는 원문 확인 후 인용하며 제한 반응물 기준이 다른 단계 수율 단순 곱셈 금지.
- ASKCOS S01 raw top 1–3 temperatures are 270.73196086585517, 269.9738682568073, 268.1166935920715 K, corresponding to −2.418039, −3.176132, −5.033306 °C. The 2nd raw value is not 270.00 K. Methanol is absent from rank 1 and present at rank 2; Cl is absent from rank 3. S02 raw temperatures are 301.81007832884785, 299.1054120361805, 298.6392867565155 K (=28.660078, 25.955412, 25.489287 °C). Scores are neither probabilities nor yields. Do not treat agent amounts as validated stoichiometry. See the raw responses under raw/conditions/askcos_context_recommender/AIz-R01-LITEXP and Parrot top3 CSVs under raw/parrot.
- DRFP Exp05: jablonkagroup/uspto_yield revision 6dc5f59536eb7fa882bce73f3e3361452a2d2da0, 공식 세 split 각 12188행 동일, 총 36564행; 유효 train 11955, 내부 9564/2391 seed42. 필터, label 정의, RF 및 fingerprint 설정, baseline 정의 원본 확인. 공식 split 결함과 내부 holdout 구분. SMARTS 근사 반응군 95/14, 최대 Tanimoto 0.274/0.386, MAE/RMSE/R² 및 baseline 모두 본문에 포함. drfp_holdout_vs_baseline.png 및 drfp_domain_support.png 실제 삽입.
- MOPAC reporting includes same-attempt heat of formation/HOMO/LUMO/gap as well as GNORM. Exact E02→E03 values and interpretation limits are in the section below. Discuss atom charges only where atom mapping is demonstrated.
- EPI KOWWIN 산출 logKow와 WSKOWWIN 사용자 입력 구분. 내부 DB 포함 표를 모두 추정값이라 쓰지 않는다. S01 온도 그림의 실제 점과 수직 기준선 확인, 없는 ester/문헌 온도 표시 주장 금지. MP 추정 7.85 vs DB28 차이, ester 휘발, S02 ethanol 환류/압력 및 염산염 용해성은 원문 확인 범위에서 논의. 순물질 MP/BP로 용액 상태 확정 금지.
- DS 표시 모드는 기록과 실제 이미지 대조, 불확실하면 3D 구조 화면으로 표현. 세 그림에서 aryl/CF3/carbonyl/두 N의 환경 정성 해석. RDKit 전체 그래프의 모든 반응 중심을 캡션에 반영하고 reaction_center_approach_vectors_3d.png 실제 삽입. aryl 방향 차이와 CF3 두 방향 중앙값 동일의 의미 설명. 위치선택성 단정 금지.
- 기준 문헌 서지 및 조건 DOI 원문 대조. 모델 원논문과 데이터셋 revision은 확인된 서지만 인용. 문헌 염기 당량, 온도, 용해성, 위치선택성 관찰을 실제 원문 확인 후 AI 후보 평가에 연결.

## 독립 원본 대조 결과 — 최신 내용 검수 계약 보충

아래 정밀 수치는 연결된 Experiment 원본에서 다시 읽은 파생 검수 메모다. 원본 파일은 수정하지 않았다. 본문 수치 및 표는 반드시 bundle에 연결된 원본을 최종 대조한다.

### 구조 및 염소 표기
- Celecoxib 저장 SMILES의 pyrazole 결합은 p-tolyl이 C5, CF3가 C3, p-sulfamoylphenyl이 N1에 연결되고 C4가 H인 구조와 일치한다. RDKit 분자식은 C17H14F3N3O2S다. S02는 arylhydrazine의 sulfonamide를 보존한다. 이는 구조 검증이고 생성 위치선택성의 기작 증명은 아니다.
- RDKit은 `Cl`과 `[ClH]`를 모두 중성 HCl 그래프로 표준화하고, `[Cl-]`는 음전하 chloride, `[Cl]`은 중성 단일 염소 원자로 해석한다. 실험 투입 역할/당량은 SMILES 그래프만으로 정하지 않는다. ASKCOS S02 원본은 `[ClH]`를 reactant로 포함한다. Parrot 원본 reaction SMILES는 `Cl`을 포함하고 조건 CSV에는 Cl 필드가 나타나므로 ASKCOS와 species 표현이 같다고 쓰지 않는다. 빈 reagent 필드는 reactant 입력을 지우지 않는다.

### 조건 원본 정밀값
- ASKCOS S01 top 1–3 (temperature K / 환산 °C / score): 270.73196086585517 / −2.418039 / 0.03480021; 269.9738682568073 / −3.176132 / 0.03012143; 268.1166935920715 / −5.033306 / 0.01423248. 2순위는 270.00 K가 아니다. 기존 표/설명에 `270.00 K`가 있으면 원본상 269.973868 K로 정정한다. Methanol은 1순위에 없고 2순위에만 있다. Cl은 1·2순위에 있으며 3순위에는 없다.
- ASKCOS S02 top 1–3: 301.81007832884785 / 28.660078 °C / score 0.28865942; 299.1054120361805 / 25.955412 °C / 0.03330038; 298.6392867565155 / 25.489287 °C / 0.03227581.
- Parrot S01 score −2.2676, −2.5014, −2.9515 (top 1–3); top-1 solvent CCOCC/reagent Cl and C[O-].[Na+]; top-2 solvent COC(C)(C)C/reagents Cl and C[O-].[Na+]; top-3 solvent C1CCOC1/base [H-].[Na+]. Parrot S02 scores −1.2558, −2.1196, −2.5905; top-1 CCO solvent and empty reagent fields, top-2 CCO plus Cl reagent, top-3 CO solvent and empty reagent fields. These are fields as exported; no Parrot temperature was supplied. Neither model score is a probability or yield, and ASKCOS numeric agent amounts are not experimentally validated stoichiometry.
- Sources: `raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/response.json`, matching S02; `raw/parrot/AIZ-R01-S01.top3.csv`, matching S02.

### DRFP Experiment05 수치
- Dataset `jablonkagroup/uspto_yield` revision `6dc5f59536eb7fa882bce73f3e3361452a2d2da0`; train/validation/test have 12,188 rows each and identical reaction-label records (36,564 total). Official split metrics are invalid for independent generalization assessment. Train split has 11,955 valid/filter-passing rows; internal seed-42 split is 9,564/2,391. `yield` is the mean of CalculatedYield and TextMinedYield; labels can exceed 100. Exploratory labels were constrained to [0,100]. DRFP is 2,048-bit; RF settings are 120 trees, max depth 20, min leaf 3, sqrt features, two jobs. Internal holdout MAE 19.9857102 percentage points, RMSE 23.8305928, R² 0.0782459. Train-mean baseline: MAE 20.9479256, RMSE 24.8300645, R² −0.0006936. Coarse SMARTS screens found 95 Claisen and 14 pyrazole-cyclocondensation rows; maximum DRFP Tanimoto was 0.274/0.386 for S01/S02. This does not justify target yield adoption; both accepted AI yields remain null. Cite `analysis/experiment05/uspto_yield_audit.json`, `drfp_rf_metrics.json`, `drfp_domain_summary.json` and insert the existing `drfp_holdout_vs_baseline.png` and `drfp_domain_support.png`.

### MOPAC same-attempt values
- The tuple order below is heat of formation (kcal mol⁻¹) / HOMO / LUMO / gap (eV) / GNORM (kcal mol⁻¹ Å⁻¹). E02→E03 best: Celecoxib −173.31626/−9.477/−1.319/8.158/6.35967 → −173.21660/−9.488/−1.318/8.170/0.59832; 4-methylacetophenone −37.40077/−9.810/−0.720/9.090/0.30596 → −37.32308/−9.808/−0.717/9.091/0.24989; ethyl trifluoroacetate −250.89123/−11.948/−0.610/11.338/0.88204 → −250.89355/−11.947/−0.610/11.337/0.41486; diketone −220.72638/−9.945/−1.157/8.788/1.26959 → −221.68246/−9.953/−1.133/8.820/0.50798; hydrazine free base −60.33245/−8.858/−0.546/8.312/9.28653 → −60.62200/−8.839/−0.583/8.256/1.34845; HCl −36.23526/−11.744/2.561/14.305/1.80826 (no retry). E03 is an attempted geometry improvement; GNORM 0.1 remains unmet for every reported species. Keep normal termination and SCF convergence separate from geometry convergence. Do not infer reaction barriers or yields. Atomic charge values should be assigned to a reaction center only when atom correspondence is independently established; otherwise report that mapping limit.
- Sources: `analysis/experiment02/mopac/parsed/mopac_results.json`, `analysis/experiment03/mopac_best_results.json`, and the linked original outputs/ARC files.

### 문헌 검증 범위 및 산출물 제한
- Scholtz C, Riley DL, “Improved batch and flow syntheses of the nonsteroidal anti-inflammatory COX-2 inhibitor celecoxib,” *Reaction Chemistry & Engineering* 2021, 6, 138–146, DOI 10.1039/D0RE00346H. Publisher text reports S01 1.0 eq 4-MAP, 1.1 eq ETFA, 1.4 eq sodium in absolute ethanol, RT, 3 h, isolated quantitative yield after workup; S02 1.1 eq diketone/1.0 eq hydrazine hydrochloride, 0.08 M in absolute ethanol, 80 °C, 17 h, isolated 90%. Authors explicitly report the optimized batch process total reaction time 20 h and overall isolated yield 90%. Do not multiply isolated stage yields. FDA subsequent official administrative record states initial Celebrex approval on 1998-12-31, NDA 20-998; the original approval PDF is retained as a direct source but its text was not extractable in this check. PubChem identity remains subject to the saved CID 2662 entry and RDKit structure check.
- EPI, DS, and RDKit conclusions must follow the experiment records and image captions. Do not describe a DS display mode beyond what the saved capture/provenance confirms. Do not equate EPI internal database matches with independent measured values, hydrazine free base with its hydrochloride, or geometric accessibility descriptors with rate/regioselectivity.

#### MOPAC reaction-center charge mapping checked from atom order
The Experiment02 starting SDF and Experiment03 best-geometry SDF retain the same atom-symbol order for the compared structures; the paired MOPAC charge CSV atom indices are 1-based. In the S01 4-methylacetophenone SDF atom 1 is the α-methyl carbon (−0.659719 e in E02; −0.659809 e in E03) and atom 2 is carbonyl carbon (+0.659558; +0.658777). Ethyl trifluoroacetate carbonyl carbon is atom 4 (+0.587135; +0.587136). In the diketone, atom 6 is the aryl-side carbonyl carbon (+0.646661; +0.652541), and atom 9 is the CF3-side carbonyl carbon (+0.557753; +0.560169). In 4-sulfamidophenylhydrazine, atom 1 is terminal N (−0.432766; −0.430976) and atom 2 is aryl-bound N (−0.328477; −0.324624). These are MOPAC net atomic charges from different, incompletely optimized input/retry geometries; use only as qualitative electronic descriptors with model/geometry limits, not as acidity, nucleophilicity, mechanism proof, barriers or yields. Evidence: `analysis/experiment02/mopac/preparation_v4/starting_structures_mmff94/`, `analysis/experiment03/mopac_best_arc_geometries_partial.sdf`, `analysis/experiment02/mopac/parsed/mopac_atomic_charges.csv`, and `analysis/experiment03/mopac_best_atomic_charges.csv`.


## 3차 보고서(16쪽) 오류 방지용 대상별 판정표 — 필수, 이전 모호한 표현보다 우선
이 절은 본문 복사용 초안이 아니라 검산 기준이다. 원본과 충돌하면 원본을 확인하고 차이를 기록한다.
- S02 생성물 연결성: terminal NH2 유래 N2는 CF3-side carbonyl 유래 C3와, aryl-bound N1은 aryl-side carbonyl 유래 C5와 결합한다. 가능한 기작은 말단 N의 CF3-side 첨가/축합, 다른 N의 고리화 및 탈수이다. 실제 시간 순서나 regioselectivity는 입증되지 않았다. aryl-side에 말단 N이 결합하여 그대로 목표물이 된다는 설명, 탈알코올화 설명은 FAIL. S01과 S02 이탈기를 혼동하지 않는다.
- ASKCOS 숫자 amount 필드: 원본 필드명과 숫자를 그대로 표시할 수 있으나 검증된 당량이라는 근거가 없으므로 eq/당량으로 변환하거나 문헌 당량과 비교하지 않는다. 문헌 당량은 별도 표에만 표시. S02 [ClH] reactant는 염산염 분리 표현이며 별도 산 첨가 추천으로 단정 금지.
- EPI 필수 5종 MP/BP (°C, 추정): 4-methylacetophenone 7.85/209.72; ethyl trifluoroacetate −85.17/60.16; β-diketone 56.47/268.17; hydrazine free base 131.93/351.92; Celecoxib 212.62/500.04. Exp06–08 원본 대조 후 표에 모두 포함. DB MP 28 및 158은 별도 참고값. S01 −5.03~−2.42°C < 4-MAP MP 7.85 및 DB28: 순물질 고체 예상, 액체라고 쓰면 FAIL. ETFA는 MP와 BP 사이, 문헌 25°C에서도 순물질 액체 예상; 휘발/혼합 가능성만 논의. S02 25.49~28.66°C < diketone MP56.47: 순물질 고체 예상; 문헌 80°C는 MP보다 높음. 용액 용해/석출/반응성 확정 금지. Hydrazine free base 수치로 HCl salt 상태 판단 금지. Celecoxib는 S02 생성물이지 S01 출발물질 아님. BP는 열분해 안정성 근거 아님. logS 무차원.
- RDKit Exp07: 2.5Å probe의 최근접 비결합 중원자 거리 중앙값 1.781/3.297Å는 S02 β-diketone aryl-side carbonyl C5 두 방향, 2.666/2.666Å는 같은 분자의 CF3-side carbonyl C8 두 방향(0-based RDKit). S01 4-MAP α-C 또는 carbonyl에 이 수치 배정 금지. 4-MAP에 CF3 없음. MOPAC 1-based atom6/9와 RDKit 0-based C5/C8 구분. 실제 원본에서 conformer 수/선택 기준/거리 정의 확인. carbonyl만 107° Bürgi–Dunitz, α-C와 hydrazine N은 결합벡터합 반대 방향 근사. 방향 차이는 기하학적 관찰이지 속도/선택성 증명 아님.
- MOPAC: 위 same-attempt 표와 charge mapping을 사용하여 S01 α-C/ester carbonyl, S02 두 carbonyl/두 N의 전자 환경을 각각 비교한다. E02와 E03 값을 섞지 않고 전하의 실행 ID와 원자 번호 명시. 중성 ketone HOMO로 enolate 형성 평형을 증명하거나 전체 LUMO로 특정 원자 친전자성을 확정하지 않는다. 전하와 기하학적 지표가 다른 방향을 시사할 수 있음을 논의하고 결론을 유보한다. GNORM 단위 kcal/(mol·Å). 단순 수치표+한계 반복만으로 분석 충족 처리 금지.
- DRFP: BH 전용 XGBoost와 Exp05 USPTO Random Forest를 별도 행/절로 설명. 위 RF 설정과 label 정의, 필터, split, baseline, 성능 모두 유지. fingerprint radius=3/min_radius=0/rings 포함 여부는 코드 대조. 그림 holdout은 MAE/RMSE 막대만, R²는 표에서 확인; domain 그림은 SMARTS 표본 수와 최대 Tanimoto이지 분포가 아니다.
- DS 세 그림의 실제 표시 모드 확인, 불확실하면 3D 구조 화면. diketone carbonyl 주변 및 hydrazine 두 N의 공간적 환경을 정성 관찰하고 별도 RDKit 결과와 연결. DS 정량 계산을 했다고 쓰지 않는다. Pi 버전 확인과 Feynman help/version timeout을 구분하고 원본 확인.
- S01 온도 그림은 가로축 온도/MP, 세 점과 4-MAP 추정 MP7.85 및 DB MP28 수직선이다. 문헌25/80°C 선이 있다고 쓰지 않는다. 다른 그림도 실제 픽셀/축/범례 확인. 전체 2D 경로 그림과 원자 매핑 그림은 역할이 다르다.
- 단계별 종합 논의: S01 조건 후보 우선순위+염기/산 중화+저온 물성+전자 환경+문헌 비교; S02 EtOH 일치+온도 차이+염 형태+두 carbonyl 전하/방향별 접근성+문헌 비교. 각 단계 AI 수율 null 및 실험 미검증을 연결하여 판단한다. 기존 산염기 문헌 분석은 용매와 출처 확인 후 활용. 새 실험 금지.

```

## Current run results and linked source evidence

```json
{
  "schema_version": 1,
  "run_id": "celecoxib-20261214-experiment01-askcos-local",
  "created_utc": "2026-12-17T13:52:37+00:00",
  "ready_for_report": true,
  "report_coverage": {
    "complete": true,
    "selected_route_id": "AIz-R01-LITEXP",
    "required_models": {
      "conditions": [
        "askcos_context_recommender",
        "parrot"
      ],
      "yields": [
        "rxn_yields",
        "drfp_regressor"
      ]
    },
    "missing": [],
    "note": "Coverage is a recording check, not chemical validation or model performance."
  },
  "target": {
    "schema_version": 1,
    "target_id": "celecoxib",
    "name": "Celecoxib",
    "name_ko": "세레콕시브",
    "molecular_form": "neutral_parent",
    "pubchem_cid": 2662,
    "inchikey": "RZEKVGVHFLEQIL-UHFFFAOYSA-N",
    "molecular_formula": "C17H14F3N3O2S",
    "smiles": "CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F",
    "structure_source": "https://pubchem.ncbi.nlm.nih.gov/compound/2662",
    "source_checked_on": "2026-12-05",
    "local_structure_validation": "verified_by_RDKit; see analysis/experiment02/structure_validation.json",
    "selection_reason": "세레콕시브는 구조와 합성 문헌을 확인할 수 있어, AI가 제안한 경로를 문헌과 비교하고 단계별 조건 및 수율 모델의 적용 가능성을 검토하기에 적합하다고 판단하였다. 본 과제에서는 한 물질로 범위를 고정하고 경로 탐색부터 보고서 작성까지의 재현성을 평가한다. 새로운 약물이나 새로운 합성법의 발견을 전제로 하지 않는다.",
    "selection_reason_status": "planning_note_not_final_report",
    "literature_starting_point": "https://doi.org/10.1039/D0RE00346H"
  },
  "config": {
    "schema_version": 1,
    "project_title": "AI 기반 세레콕시브 합성 경로·조건·수율 검토",
    "target_file": "inputs/celecoxib.json",
    "default_mode": "existing_local_cpu_models_with_school_optional_software",
    "heavy_execution_location": "existing model-specific CPU environments sequentially; ASKCOS FP in isolated Ubuntu WSL2; MOPAC on Windows CPU",
    "route_search": {
      "iteration_limit": 100,
      "time_limit_seconds": 120,
      "max_transforms": 6,
      "outer_timeout_seconds": 600,
      "report_routes": 3,
      "condition_routes": 1,
      "automatic_retries": 0,
      "max_documented_environment_fix_retries": 1
    },
    "conditions": {
      "top_k_per_model_per_step": 3,
      "primary_model": "askcos_context_recommender",
      "comparison_model": "parrot"
    },
    "yields": {
      "model_ids": [
        "rxn_yields",
        "drfp_regressor"
      ],
      "require_checkpoint_domain_review": true,
      "allow_out_of_domain_numeric_claims": false,
      "missing_value": null
    },
    "report": {
      "writer_model": "solar-pro-4",
      "preferred_harness": "opencode",
      "remote_writing_allowed_on_laptop": true,
      "language": "Korean",
      "limit_pages": 20,
      "suggested_pages": "about 15 pages; maximum 20",
      "formats": [
        "docx",
        "pdf"
      ],
      "required_categories": [
        "routes",
        "conditions",
        "yields"
      ],
      "accept_documented_failures": true,
      "require_structure_images": true,
      "manual_prose_editing": false,
      "body_font_size_pt": 11,
      "format": "DOCX",
      "authoring_model": "Solar Pro 4"
    },
    "optional_analyses": {
      "harness_comparison": "Experiment08 not run: provider mapping and no-charge/remaining quota not established. Solar Pro 4 was not called.",
      "mopac": "Experiment02/03 outputs only; GNORM target unmet; no Experiment08 execution.",
      "episuite": "Experiment08: MPBPWIN v1.43 estimates for ethyl trifluoroacetate, beta-diketone, and neutral hydrazine free base; reuse Experiment06/07 for Celecoxib and 4-methylacetophenone. Distinguish EPI internal references and literature data.",
      "discovery_studio": "Experiment06 complete CPK images reused. Experiment08 new DS reaction-center work not completed; RDKit atom highlight figure is not DS output.",
      "rdkit_accessibility": "Reuse Experiment07 data; no conformer or quantitative accessibility rerun in Experiment08."
    }
  },
  "manifest": {
    "schema_version": 1,
    "run_id": "celecoxib-20261214-experiment01-askcos-local",
    "created_utc": "2026-12-14T05:46:02+00:00",
    "source_commit": "3617b01d0b77ecc5a42826b5137d0a8776f77ec9",
    "target_source": "inputs/celecoxib.json",
    "status": "partial",
    "execution_profile": "local_cpu_plus_remote_gemini",
    "note": "Follow-on run with actual ASKCOS FP inference and Experiment02 analysis; parent run remains unchanged. MOPAC was executed with the verified mopac.exe only; the flagged mopac-bz.exe was excluded. AI-yield values remain null. MOPAC SCF results are recorded with geometry-gradient criterion status separately.",
    "models_executed": [
      "AiZynthFinder 4.4.1 CPU (existing result reused; no rerun)",
      "Parrot USPTO CPU (existing actual route inference reused; no rerun)",
      "ASKCOS v2 Context Recommender FP CPU in WSL2 (existing actual route inference reused; no rerun)",
      "Yield-BERT USPTO milligram exploratory CPU (raw standardized outputs only; scaler unresolved)",
      "DRFP 2048-bit features; Buchwald-Hartwig regressor out of domain",
      "MOPAC v23.2.6 PM6 EPS=78.4 CPU, six isolated route components; flagged BZ excluded"
    ],
    "experiment02_summary": "See analysis/experiment02/EXPERIMENT02_REPORT.md and analysis/experiment02/mopac/parsed/mopac_results.json",
    "experiment03_followup": {
      "status": "completed_partial",
      "report": "analysis/experiment03/EXPERIMENT03_REPORT.md",
      "mopac_comparison": "analysis/experiment03/mopac_best_results.json",
      "mopac_additional_attempts_per_molecule_max": 2,
      "mopac_total_additional_runtime_seconds": 43.969,
      "mopac_gnorm_target_met_count": 0,
      "school_remaining_tasks": "../../school_handoff/SCHOOL_START_PROMPT_KO.txt",
      "solar_pro4_called": false,
      "final_report_written": false
    },
    "experiment04_followup": {
      "status": "source_review_complete_approvals_pending",
      "report": "analysis/experiment04/EXPERIMENT04_REPORT.md",
      "source_audit": "analysis/experiment04/source_audit.json",
      "approval_queue": "analysis/experiment04/approval_queue.json",
      "environment": "analysis/experiment04/environment_harness_status.json",
      "validation": "analysis/experiment04/validation_experiment04.json",
      "new_downloads": 0,
      "new_installs": 0,
      "new_ai_inference_calls": 0,
      "accepted_ai_yields_percent": {
        "AIZ-R01-S01": null,
        "AIZ-R01-S02": null
      },
      "mopac_rerun": false,
      "solar_pro4_called": false,
      "final_report_written": false
    },
    "experiment05_followup": {
      "status": "completed_partial_approval_gates_pending",
      "report": "analysis/experiment05/EXPERIMENT05_REPORT.md",
      "data_audit": "analysis/experiment05/uspto_yield_audit.json",
      "drfp_metrics": "analysis/experiment05/drfp_rf_metrics.json",
      "domain_assessment": "analysis/experiment05/drfp_domain_summary.json",
      "download_verification": "analysis/experiment05/download_verification.json",
      "software_security_review": "analysis/experiment05/software_security_review.json",
      "dataset_downloaded_bytes": 14327237,
      "epi_downloaded_bytes": 92877272,
      "official_split_leakage_detected": true,
      "accepted_ai_yield_percent": {
        "AIZ-R01-S01": null,
        "AIZ-R01-S02": null
      },
      "epi_executed": false,
      "pi_feynman_installed": false,
      "solar_pro4_called": false,
      "final_report_written": false
    },
    "experiment06_followup": {
      "status": "partial_laptop_followup",
      "report": "analysis/experiment06/EXPERIMENT06_REPORT.md",
      "results": "analysis/experiment06/experiment06_results.json",
      "discovery_studio": "initial_frame_incomplete_followed_by_verified_full_structure_visualizations",
      "initial_discovery_studio_status": "partial_visualization_capture_frame_incomplete",
      "epi_suite": "INFERENCE_VERIFIED_PARTIAL_PROPERTY_SCOPE",
      "pi": "installed_cli_verified_no_model_call",
      "feynman": "installed_version_verified_help_timeout_no_model_call",
      "prior_inference_repeated": false,
      "solar_pro4_called": false,
      "final_report_written": false,
      "latest_addendum": "WSKOWWIN v1.42 water-solubility inference and complete DS structure framing",
      "wskowwin_status": "INFERENCE_VERIFIED",
      "wskowwin_raw": {
        "path": "analysis/experiment06/epi_suite/wskowwin_v1.42_celecoxib.dat",
        "sha256": "eef6e726f45e3a0b9d0bfaa92812a23329b817fd538bc65699ef2afcec1cc24d"
      },
      "discovery_studio_followup_status": "VISUALIZATION_CAPTURE_VERIFIED",
      "discovery_studio_images": [
        {
          "compound": "Celecoxib",
          "path": "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
          "sha256": "bf08c464f9291a09f6d5dc0431e80835c6a86da369111ebabbf169178dadb8cb",
          "operation": "existing six-entry SDF opened; full 3D CPK structure visible in viewport; figure is a crop of the application screenshot"
        },
        {
          "compound": "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione",
          "path": "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
          "sha256": "9cfa9d9fe51b50d6474630e414fba47ad247413ba81a9069fd9ac18b5fb77557",
          "operation": "existing SDF-derived one-entry view; View > Transform > Fit To Screen"
        },
        {
          "compound": "4-sulfamidophenylhydrazine",
          "path": "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png",
          "sha256": "53c36d5260e9bc02d191429fe4b0a3e86096643b9415d2e9de190129a19b0f47",
          "operation": "existing SDF-derived one-entry view; View > Transform > Fit To Screen; figure is a crop of the application screenshot"
        }
      ]
    },
    "experiment07_followup": {
      "status": "partial_success",
      "report": "analysis/experiment07/EXPERIMENT07_REPORT.md",
      "results": "analysis/experiment07/experiment07_results.json",
      "status_table": "analysis/experiment07/model_status.csv",
      "manifest": "analysis/experiment07/experiment07_manifest.json",
      "manifest_sha256": "b85063726f4726c60b00e138b4e3f5a1cbbb188d65ef13bbf26126736556d7ba",
      "summary": "One new MPBPWIN analyte; three unavailable; MOPAC applicability review; RDKit accessibility descriptors; harness comparison not run."
    },
    "experiment08_followup": {
      "status": "partial_success",
      "report": "analysis/experiment08/EXPERIMENT08_REPORT.md",
      "results": "analysis/experiment08/experiment08_results.json",
      "status_table": "analysis/experiment08/model_status.csv",
      "manifest": "analysis/experiment08/experiment08_manifest.json",
      "manifest_sha256": "965059c020ff8d7415c1bfb04c3a3af9169b99a824c6b8715fbcb83cb913704b",
      "summary": "Three additional MPBPWIN outputs verified by input SMILES; RDKit reaction-center illustration and phase comparison generated. User resumed Discovery Studio; existing six-structure SDF loaded but Graphics viewport remained black, so no new DS reaction-center visualization was completed. Same-model harness calls remain unrun due unverified provider/cost/quota.",
      "solar_pro4_called": false,
      "final_report_written": false,
      "discovery_studio_retry": "FAILED_RENDER_BLACK_GRAPHICS_VIEW"
    }
  },
  "results": {
    "schema_version": 1,
    "target_id": "celecoxib",
    "target_smiles": "CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F",
    "stage_status": {
      "routes": "partial",
      "conditions": "ok",
      "yields": "blocked"
    },
    "routes": [
      {
        "route_id": "AIz-R01-LITEXP",
        "model_id": "aizynthfinder",
        "status": "partial",
        "selection_reason": "R01 directly matches a literature-supported pyrazole cyclocondensation; its stock diketone leaf was expanded with a separately labelled literature Claisen step. R02 is the same diketone tautomer; R03 compresses several transformations; R04/R05 lack baseline condition validation.",
        "raw_path": "raw/aizynthfinder/route_reactions.json",
        "steps": [
          {
            "step_id": "AIZ-R01-S01",
            "reaction_smiles": "CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1",
            "reactants": [
              "CC(=O)c1ccc(C)cc1",
              "CCOC(=O)C(F)(F)F"
            ],
            "product_smiles": "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1",
            "source_type": "literature_expansion_not_ai_prediction",
            "literature_source": "SR2021",
            "literature_conditions": {
              "base": "sodium ethoxide in situ from sodium",
              "equiv": 1.4,
              "solvent": "absolute ethanol",
              "temperature_c": 25,
              "duration_h": 3,
              "reactant_equiv": {
                "4-methylacetophenone": 1.0,
                "ethyl trifluoroacetate": 1.1
              }
            },
            "literature_yield": {
              "value_percent": 100,
              "type": "isolated",
              "not_ai_prediction": true
            }
          },
          {
            "step_id": "AIZ-R01-S02",
            "reaction_smiles": "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1",
            "reactants": [
              "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1",
              "NNc1ccc(S(N)(=O)=O)cc1",
              "[ClH]"
            ],
            "product_smiles": "Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1",
            "source_type": "AiZynthFinder_R01_literature_matched",
            "literature_source": "SR2021",
            "literature_conditions": {
              "reactant_salt": "4-sulfamidophenylhydrazine hydrochloride",
              "reactant_equiv": {
                "diketone": 1.1,
                "hydrazine_hydrochloride": 1.0
              },
              "solvent": "absolute ethanol",
              "temperature_c": 80,
              "duration_h": 17,
              "concentration_m": 0.08,
              "base": "not specified"
            },
            "literature_yield": {
              "value_percent": 90,
              "type": "isolated",
              "not_ai_prediction": true
            }
          }
        ]
      }
    ],
    "conditions": [
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S01",
        "model_id": "parrot",
        "status": "ok",
        "candidates": [
          {
            "rank": 1,
            "catalyst": null,
            "solvents": [
              "CCOCC"
            ],
            "reagents": [
              "Cl",
              "C[O-].[Na+]"
            ],
            "temperature_original": null,
            "temperature_unit": null,
            "temperature_scope": null,
            "time_original": null,
            "time_unit": null,
            "score": -2.2676,
            "score_name": "scores",
            "raw_row": 2
          },
          {
            "rank": 2,
            "catalyst": null,
            "solvents": [
              "COC(C)(C)C"
            ],
            "reagents": [
              "Cl",
              "C[O-].[Na+]"
            ],
            "temperature_original": null,
            "temperature_unit": null,
            "temperature_scope": null,
            "time_original": null,
            "time_unit": null,
            "score": -2.5014,
            "score_name": "scores",
            "raw_row": 3
          },
          {
            "rank": 3,
            "catalyst": null,
            "solvents": [
              "C1CCOC1"
            ],
            "reagents": [
              "[H-].[Na+]"
            ],
            "temperature_original": null,
            "temperature_unit": null,
            "temperature_scope": null,
            "time_original": null,
            "time_unit": null,
            "score": -2.9515,
            "score_name": "scores",
            "raw_row": 4
          }
        ],
        "response_format": "parrot-csv",
        "normalization_notes": {
          "canonical_reaction_smiles": "CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1",
          "raw_candidate_count": 15,
          "temperature_note": "No unit is encoded in CSV. USPTO config has use_temperature=false. Do not infer a unit or fill other rows."
        },
        "score_note": "Original model score; not a yield or calibrated experimental success probability.",
        "raw_path": "raw/conditions/parrot/AIz-R01-LITEXP/AIZ-R01-S01/response.csv"
      },
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S02",
        "model_id": "parrot",
        "status": "ok",
        "candidates": [
          {
            "rank": 1,
            "catalyst": null,
            "solvents": [
              "CCO"
            ],
            "reagents": [],
            "temperature_original": null,
            "temperature_unit": null,
            "temperature_scope": null,
            "time_original": null,
            "time_unit": null,
            "score": -1.2558,
            "score_name": "scores",
            "raw_row": 2
          },
          {
            "rank": 2,
            "catalyst": null,
            "solvents": [
              "CCO"
            ],
            "reagents": [
              "Cl"
            ],
            "temperature_original": null,
            "temperature_unit": null,
            "temperature_scope": null,
            "time_original": null,
            "time_unit": null,
            "score": -2.1196,
            "score_name": "scores",
            "raw_row": 3
          },
          {
            "rank": 3,
            "catalyst": null,
            "solvents": [
              "CO"
            ],
            "reagents": [],
            "temperature_original": null,
            "temperature_unit": null,
            "temperature_scope": null,
            "time_original": null,
            "time_unit": null,
            "score": -2.5905,
            "score_name": "scores",
            "raw_row": 4
          }
        ],
        "response_format": "parrot-csv",
        "normalization_notes": {
          "canonical_reaction_smiles": "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.Cl.NNc1ccc(S(N)(=O)=O)cc1>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1",
          "raw_candidate_count": 15,
          "temperature_note": "No unit is encoded in CSV. USPTO config has use_temperature=false. Do not infer a unit or fill other rows."
        },
        "score_note": "Original model score; not a yield or calibrated experimental success probability.",
        "raw_path": "raw/conditions/parrot/AIz-R01-LITEXP/AIZ-R01-S02/response.csv"
      },
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S01",
        "model_id": "askcos_context_recommender",
        "status": "ok",
        "candidates": [
          {
            "rank": 1,
            "agents": [
              {
                "smi_or_name": "CC(=O)c1ccc(C)cc1",
                "role": "REACTANT",
                "amt": 1.0,
                "amt_unit": null
              },
              {
                "smi_or_name": "CCOC(=O)C(F)(F)F",
                "role": "REACTANT",
                "amt": 1.2264198064804077,
                "amt_unit": null
              },
              {
                "smi_or_name": "Cl",
                "role": "UNKNOWN",
                "amt": 1.8364770412445068,
                "amt_unit": null
              },
              {
                "smi_or_name": "COC(C)(C)C",
                "role": "UNKNOWN",
                "amt": 14.041703224182129,
                "amt_unit": null
              },
              {
                "smi_or_name": "CO[Na]",
                "role": "UNKNOWN",
                "amt": 1.3506088256835938,
                "amt_unit": null
              }
            ],
            "catalyst": [],
            "solvents": [],
            "reagents": [],
            "unassigned_agents": [
              "Cl",
              "COC(C)(C)C",
              "CO[Na]"
            ],
            "temperature_original": 270.73196086585517,
            "temperature_unit": "K",
            "time_original": null,
            "time_unit": null,
            "score": 0.03480020978320285,
            "score_name": "score",
            "raw_index": 0
          },
          {
            "rank": 2,
            "agents": [
              {
                "smi_or_name": "CC(=O)c1ccc(C)cc1",
                "role": "REACTANT",
                "amt": 1.0,
                "amt_unit": null
              },
              {
                "smi_or_name": "CCOC(=O)C(F)(F)F",
                "role": "REACTANT",
                "amt": 1.215440034866333,
                "amt_unit": null
              },
              {
                "smi_or_name": "CO",
                "role": "UNKNOWN",
                "amt": 12.066587448120117,
                "amt_unit": null
              },
              {
                "smi_or_name": "Cl",
                "role": "UNKNOWN",
                "amt": 1.2866345643997192,
                "amt_unit": null
              },
              {
                "smi_or_name": "COC(C)(C)C",
                "role": "UNKNOWN",
                "amt": 16.897350311279297,
                "amt_unit": null
              },
              {
                "smi_or_name": "CO[Na]",
                "role": "UNKNOWN",
                "amt": 1.4082540273666382,
                "amt_unit": null
              }
            ],
            "catalyst": [],
            "solvents": [],
            "reagents": [],
            "unassigned_agents": [
              "CO",
              "Cl",
              "COC(C)(C)C",
              "CO[Na]"
            ],
            "temperature_original": 269.9738682568073,
            "temperature_unit": "K",
            "time_original": null,
            "time_unit": null,
            "score": 0.030121426603923297,
            "score_name": "score",
            "raw_index": 1
          },
          {
            "rank": 3,
            "agents": [
              {
                "smi_or_name": "CC(=O)c1ccc(C)cc1",
                "role": "REACTANT",
                "amt": 1.0,
                "amt_unit": null
              },
              {
                "smi_or_name": "CCOC(=O)C(F)(F)F",
                "role": "REACTANT",
                "amt": 1.2283375263214111,
                "amt_unit": null
              },
              {
                "smi_or_name": "COC(C)(C)C",
                "role": "UNKNOWN",
                "amt": 15.605910301208496,
                "amt_unit": null
              },
              {
                "smi_or_name": "CO[Na]",
                "role": "UNKNOWN",
                "amt": 1.556790828704834,
                "amt_unit": null
              }
            ],
            "catalyst": [],
            "solvents": [],
            "reagents": [],
            "unassigned_agents": [
              "COC(C)(C)C",
              "CO[Na]"
            ],
            "temperature_original": 268.1166935920715,
            "temperature_unit": "K",
            "time_original": null,
            "time_unit": null,
            "score": 0.014232483170678153,
            "score_name": "score",
            "raw_index": 2
          }
        ],
        "response_format": "askcos-v2-condition",
        "normalization_notes": {
          "raw_candidate_count": 3,
          "temperature_note": "Verified v2 implementation returns kelvin; no Celsius conversion applied.",
          "agent_note": "Omitted roles remain UNKNOWN. amt is retained without an invented unit."
        },
        "score_note": "Original model score; not a yield or calibrated experimental success probability.",
        "raw_path": "raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/response.json"
      },
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S02",
        "model_id": "askcos_context_recommender",
        "status": "ok",
        "candidates": [
          {
            "rank": 1,
            "agents": [
              {
                "smi_or_name": "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1",
                "role": "REACTANT",
                "amt": 1.0,
                "amt_unit": null
              },
              {
                "smi_or_name": "NNc1ccc(S(N)(=O)=O)cc1",
                "role": "REACTANT",
                "amt": 1.0,
                "amt_unit": null
              },
              {
                "smi_or_name": "[ClH]",
                "role": "REACTANT",
                "amt": 1.1013513803482056,
                "amt_unit": null
              },
              {
                "smi_or_name": "CCO",
                "role": "UNKNOWN",
                "amt": 35.12232208251953,
                "amt_unit": null
              }
            ],
            "catalyst": [],
            "solvents": [],
            "reagents": [],
            "unassigned_agents": [
              "CCO"
            ],
            "temperature_original": 301.81007832884785,
            "temperature_unit": "K",
            "time_original": null,
            "time_unit": null,
            "score": 0.28865941850984633,
            "score_name": "score",
            "raw_index": 0
          },
          {
            "rank": 2,
            "agents": [
              {
                "smi_or_name": "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1",
                "role": "REACTANT",
                "amt": 1.0,
                "amt_unit": null
              },
              {
                "smi_or_name": "NNc1ccc(S(N)(=O)=O)cc1",
                "role": "REACTANT",
                "amt": 1.0,
                "amt_unit": null
              },
              {
                "smi_or_name": "[ClH]",
                "role": "REACTANT",
                "amt": 1.1154550313949585,
                "amt_unit": null
              },
              {
                "smi_or_name": "CCO",
                "role": "UNKNOWN",
                "amt": 26.834928512573242,
                "amt_unit": null
              },
              {
                "smi_or_name": "CCOC(C)=O",
                "role": "UNKNOWN",
                "amt": 101.86901092529297,
                "amt_unit": null
              }
            ],
            "catalyst": [],
            "solvents": [],
            "reagents": [],
            "unassigned_agents": [
              "CCO",
              "CCOC(C)=O"
            ],
            "temperature_original": 299.1054120361805,
            "temperature_unit": "K",
            "time_original": null,
            "time_unit": null,
            "score": 0.03330038195842342,
            "score_name": "score",
            "raw_index": 1
          },
          {
            "rank": 3,
            "agents": [
              {
                "smi_or_name": "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1",
                "role": "REACTANT",
                "amt": 1.0,
                "amt_unit": null
              },
              {
                "smi_or_name": "NNc1ccc(S(N)(=O)=O)cc1",
                "role": "REACTANT",
                "amt": 1.0,
                "amt_unit": null
              },
              {
                "smi_or_name": "[ClH]",
                "role": "REACTANT",
                "amt": 1.0871354341506958,
                "amt_unit": null
              },
              {
                "smi_or_name": "CCO",
                "role": "UNKNOWN",
                "amt": 28.606857299804688,
                "amt_unit": null
              },
              {
                "smi_or_name": "O",
                "role": "UNKNOWN",
                "amt": 231.06057739257812,
                "amt_unit": null
              }
            ],
            "catalyst": [],
            "solvents": [],
            "reagents": [],
            "unassigned_agents": [
              "CCO",
              "O"
            ],
            "temperature_original": 298.6392867565155,
            "temperature_unit": "K",
            "time_original": null,
            "time_unit": null,
            "score": 0.03227580546155031,
            "score_name": "score",
            "raw_index": 2
          }
        ],
        "response_format": "askcos-v2-condition",
        "normalization_notes": {
          "raw_candidate_count": 3,
          "temperature_note": "Verified v2 implementation returns kelvin; no Celsius conversion applied.",
          "agent_note": "Omitted roles remain UNKNOWN. amt is retained without an invented unit."
        },
        "score_note": "Original model score; not a yield or calibrated experimental success probability.",
        "raw_path": "raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S02/response.json"
      }
    ],
    "yields": [
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S01",
        "model_id": "rxn_yields",
        "status": "blocked",
        "value_percent": null,
        "applicability": "unknown",
        "applicable_as_yield_prediction": false,
        "reason": "USPTO patent-yield regression split by gram/milligram product mass; broad/noisy corpus with no documented per-checkpoint reaction-family/substrate scope for these reactions. Trial CPU outputs are stored only as standardized raw values in raw/yields/yieldbert_uspto_milligram_exploratory.json; the label mean/std for conversion to percent are absent.",
        "raw_path": "raw/yields/rxn_yields/AIz-R01-LITEXP/AIZ-R01-S01/review.json"
      },
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S01",
        "model_id": "drfp_regressor",
        "status": "not_applicable",
        "value_percent": null,
        "applicability": "out_of_domain",
        "applicable_as_yield_prediction": false,
        "reason": "The only existing DRFP XGBoost regressor is trained for Buchwald-Hartwig HTE C-N coupling. Claisen acylation and pyrazole cyclocondensation are outside that explicitly specialized reaction family. DRFP fingerprints were generated, but no yield was predicted or adopted.",
        "raw_path": "raw/yields/drfp_regressor/AIz-R01-LITEXP/AIZ-R01-S01/review.json"
      },
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S02",
        "model_id": "rxn_yields",
        "status": "blocked",
        "value_percent": null,
        "applicability": "unknown",
        "applicable_as_yield_prediction": false,
        "reason": "USPTO patent-yield regression split by gram/milligram product mass; broad/noisy corpus with no documented per-checkpoint reaction-family/substrate scope for these reactions. Trial CPU outputs are stored only as standardized raw values in raw/yields/yieldbert_uspto_milligram_exploratory.json; the label mean/std for conversion to percent are absent.",
        "raw_path": "raw/yields/rxn_yields/AIz-R01-LITEXP/AIZ-R01-S02/review.json"
      },
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S02",
        "model_id": "drfp_regressor",
        "status": "not_applicable",
        "value_percent": null,
        "applicability": "out_of_domain",
        "applicable_as_yield_prediction": false,
        "reason": "The only existing DRFP XGBoost regressor is trained for Buchwald-Hartwig HTE C-N coupling. Claisen acylation and pyrazole cyclocondensation are outside that explicitly specialized reaction family. DRFP fingerprints were generated, but no yield was predicted or adopted.",
        "raw_path": "raw/yields/drfp_regressor/AIz-R01-LITEXP/AIZ-R01-S02/review.json"
      }
    ],
    "failures": [
      {
        "stage": "routes",
        "model_id": "synthex",
        "status": "failed_execution",
        "reason": "Analyst exhausted three response attempts without required <reaction_conditions> section. Reviewed route also contained unsupported generic sulfonamide cleavage and bare-H N-arylation fragments; do not adopt as a chemical route.",
        "raw_path": "raw/synthex_auto_20261214-144703/manifest.json"
      },
      {
        "stage": "routes",
        "model_id": "synthex",
        "status": "partial",
        "reason": "ReactionJSON-valid exocyclic remove_group operations were not sufficient to represent chemically complete transformations: no aryl leaving group/coupling handle for N-arylation and generic C-S cleavage. Critic's satisfactory verdict was a false positive against these chemical constraints; retain raw route, reject as experimental plan.",
        "raw_path": "raw/synthex_auto_20261214-144703/reviewed_routes.json"
      },
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S01",
        "model_id": "rxn_yields",
        "status": "blocked",
        "reason": "USPTO patent-yield regression split by gram/milligram product mass; broad/noisy corpus with no documented per-checkpoint reaction-family/substrate scope for these reactions. Trial CPU outputs are stored only as standardized raw values in raw/yields/yieldbert_uspto_milligram_exploratory.json; the label mean/std for conversion to percent are absent.",
        "raw_path": "raw/yields/rxn_yields/AIz-R01-LITEXP/AIZ-R01-S01/review.json",
        "stage": "yields",
        "created_by": "model_io_v1"
      },
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S01",
        "model_id": "drfp_regressor",
        "status": "not_applicable",
        "reason": "The only existing DRFP XGBoost regressor is trained for Buchwald-Hartwig HTE C-N coupling. Claisen acylation and pyrazole cyclocondensation are outside that explicitly specialized reaction family. DRFP fingerprints were generated, but no yield was predicted or adopted.",
        "raw_path": "raw/yields/drfp_regressor/AIz-R01-LITEXP/AIZ-R01-S01/review.json",
        "stage": "yields",
        "created_by": "model_io_v1"
      },
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S02",
        "model_id": "rxn_yields",
        "status": "blocked",
        "reason": "USPTO patent-yield regression split by gram/milligram product mass; broad/noisy corpus with no documented per-checkpoint reaction-family/substrate scope for these reactions. Trial CPU outputs are stored only as standardized raw values in raw/yields/yieldbert_uspto_milligram_exploratory.json; the label mean/std for conversion to percent are absent.",
        "raw_path": "raw/yields/rxn_yields/AIz-R01-LITEXP/AIZ-R01-S02/review.json",
        "stage": "yields",
        "created_by": "model_io_v1"
      },
      {
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S02",
        "model_id": "drfp_regressor",
        "status": "not_applicable",
        "reason": "The only existing DRFP XGBoost regressor is trained for Buchwald-Hartwig HTE C-N coupling. Claisen acylation and pyrazole cyclocondensation are outside that explicitly specialized reaction family. DRFP fingerprints were generated, but no yield was predicted or adopted.",
        "raw_path": "raw/yields/drfp_regressor/AIz-R01-LITEXP/AIZ-R01-S02/review.json",
        "stage": "yields",
        "created_by": "model_io_v1"
      }
    ],
    "literature": [
      {
        "source_id": "SR2021",
        "evidence_type": "literature",
        "target_id": "celecoxib",
        "literature_route_id": "LIT-SR2021-BATCH",
        "doi": "10.1039/D0RE00346H",
        "url": "https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h",
        "scope": "두 주요 반응 단계. 4-sulfamidophenylhydrazine hydrochloride는 투입물로 취급하며 그 전구체 제조는 이 경로의 수율에 합산하지 않는다.",
        "step_ids": [
          "LIT-SR2021-BATCH-S1",
          "LIT-SR2021-BATCH-S2"
        ],
        "raw_path": "raw/literature/a05b8787bf0bb1b744287434083ffb92a5e9345a87fb6237ed528726c8949d20.json",
        "sha256": "a05b8787bf0bb1b744287434083ffb92a5e9345a87fb6237ed528726c8949d20",
        "ai_inference_executed": false,
        "ai_step_mapping": [],
        "mapping_note": "No automatic equivalence to AI route steps; compare structures and conditions after inference."
      }
    ],
    "models": [
      {
        "model_id": "aizynthfinder",
        "status": "INFERENCE_VERIFIED",
        "version": "4.4.1; revision 9859f5bc6c04c342b828aff20001504c238d7ac1",
        "python": "3.11.18",
        "device": "CPU",
        "raw_path": "raw/aizynthfinder/execution.json",
        "reason": "Reused verified local search raw output: five Celecoxib trees, 100-iteration search, all five top leaves marked in stock. R01 selected; expanded stock diketone precursor with independent literature evidence.",
        "source": "https://github.com/MolecularAI/aizynthfinder"
      },
      {
        "model_id": "synthex",
        "status": "partial",
        "version": "submission; revision e4ff392ef0e9bdd58799922444901d6e76e5e6fd; local prompt/budget patch",
        "raw_path": "raw/synthex_auto_20261214-144703/manifest.json",
        "reason": "Strategies/routes/reviewed_routes and local completion ran, but Analyst format validation failed; automatic route disconnections lack credible coupling handles. Completion reported solved stock leaf without adding steps; graph-valid is not chemically actionable.",
        "source": "https://github.com/schwallergroup/synthex/tree/submission"
      },
      {
        "model_id": "parrot",
        "status": "INFERENCE_VERIFIED",
        "version": "0fb2325567e21011589641544e32427c8244e2a9",
        "python": "3.9.25",
        "device": "CPU",
        "checkpoint_identity": "Parrot_train_in_USPTO_Condition_enhance",
        "checkpoint_sha256": "f226fcea2f9bbb510e9a2053991f50374fd3a2427391bdc0b4c7e0b59974f816",
        "raw_path": "raw/parrot/AIZ-R01-S01.summary.json",
        "reason": "Official inference.py run for both representative-route steps; exit code 0; 15 condition candidates per step. Setup verification and Celecoxib experiment outputs are separately preserved. USPTO config does not predict temperature.",
        "source": "https://github.com/wangxr0526/Parrot"
      },
      {
        "model_id": "rxn_yields",
        "status": "PARTIAL",
        "version": "d9e6b87ce1b881978490d68bfc00021e3b48127a",
        "python": "3.8.20",
        "device": "CPU",
        "checkpoint_identity": "uspto_milligram_random_test_epochs_2_pretrained_randomized/checkpoint-30204-epoch-2",
        "checkpoint_sha256": "89f5151910977bc8a0065608cde00b51bfc53d7dab34e8039b389c282008af7d",
        "raw_path": "raw/yields/yieldbert_uspto_milligram_exploratory.json",
        "reason": "Official SimpleTransformers inference ran on both steps. Raw outputs 0.0080288853 and 0.0067261667 are standardized regression values with no matching checkpoint mean/std or verified reaction-domain scope; no percent-yield prediction is adopted. Initial Windows multiprocessing failure log is preserved.",
        "source": "https://github.com/rxn4chemistry/rxn_yields"
      },
      {
        "model_id": "drfp_regressor",
        "status": "PARTIAL",
        "version": "DRFP 0.3.7; XGBoost 3.2.0",
        "python": "3.11.18",
        "device": "CPU",
        "checkpoint_identity": "Buchwald-Hartwig XGBoost regressor available, but not applied because both reactions are out of domain",
        "raw_path": "raw/drfp/experiment01.json",
        "reason": "Generated two 2048-bit reaction fingerprints (42 and 68 nonzero bits). Existing trained regressor is specific to Buchwald-Hartwig; no Celecoxib yield prediction was attempted/adopted.",
        "source": "https://github.com/reymond-group/drfp"
      },
      {
        "model_id": "askcos_context_recommender",
        "status": "blocked",
        "version": null,
        "source": "https://gitlab.com/mlpds_mit/askcosv2/context_recommender",
        "checkpoint_identity": null,
        "checkpoint_sha256": null,
        "raw_path": "raw/askcos_local/preexisting_limitations/AIZ-R01-S01/limitation.json",
        "reason": "School-only service endpoint, port, deployment version and authentication method not provided; request JSON prepared but no call made.",
        "parent_run_raw_path": "raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/limitation.json"
      },
      {
        "model_id": "askcos_context_recommender",
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S01",
        "raw_path": "raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/provenance.json",
        "source_revision": "d3422bf7681d6dd62abec214ac2ddbb319d6031f",
        "note": "Recorded school execution/review metadata, not verified by executing the model here."
      },
      {
        "model_id": "askcos_context_recommender",
        "route_id": "AIz-R01-LITEXP",
        "step_id": "AIZ-R01-S02",
        "raw_path": "raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S02/provenance.json",
        "source_revision": "d3422bf7681d6dd62abec214ac2ddbb319d6031f",
        "note": "Recorded school execution/review metadata, not verified by executing the model here."
      }
    ],
    "selected_route_id": "AIz-R01-LITEXP",
    "selected_route_reason": "AiZynthFinder R01 directly matches the published pyrazole cyclocondensation; one stock diketone precursor is expanded as a separately labelled literature Claisen step. This hybrid route is not an entirely AI-predicted route.",
    "condition_request_manifest": "inputs/conditions/AIz-R01-LITEXP/manifest.json",
    "supplementary_analyses": {
      "yield_assessment": {
        "status": "partial_no_valid_ai_yield",
        "raw_path": "analysis/experiment02/yield_model_assessment.json"
      },
      "condition_comparison": {
        "status": "reviewed",
        "raw_path": "analysis/experiment02/condition_candidates_comparison.csv",
        "temperature_figure": "analysis/experiment02/askcos_literature_temperature_comparison.png"
      },
      "structure_validation": {
        "status": "verified",
        "raw_path": "analysis/experiment02/structure_validation.json"
      },
      "mopac": {
        "status": "partial_gradient_threshold_not_met",
        "method": "PM6 COSMO EPS=78.4",
        "structure_count": 6,
        "gnorm_target": 0.1,
        "gnorm_target_met_count": 0,
        "raw_path": "analysis/experiment02/mopac/parsed/mopac_results.json",
        "bz_used": false
      },
      "episuite": {
        "status": "INFERENCE_VERIFIED_PARTIAL_PROPERTY_SCOPE",
        "raw_path": "analysis/experiment06/experiment06_results.json",
        "report_path": "analysis/experiment06/epi_suite/celecoxib_epiw_summary_transcription.txt",
        "figure_paths": [
          "analysis/experiment06/epi_suite/celecoxib_epiw_summary_original.png"
        ],
        "predictions": {
          "log_kow": {
            "value": 3.47,
            "unit": "dimensionless",
            "method": "KOWWIN v1.68"
          },
          "boiling_point": {
            "value": 500.04,
            "unit": "deg C",
            "method": "MPBPWIN v1.43; adapted Stein & Brown"
          },
          "melting_point": {
            "value": 212.62,
            "unit": "deg C",
            "method": "MPBPWIN v1.43; mean of weighted MP"
          },
          "vapor_pressure_25C": [
            {
              "value": 1.19e-09,
              "unit": "mm Hg",
              "method": "MPBPWIN modified Grain"
            },
            {
              "value": 1.59e-07,
              "unit": "Pa",
              "method": "MPBPWIN modified Grain"
            }
          ],
          "subcooled_liquid_vapor_pressure_25C": [
            {
              "value": 2.74e-08,
              "unit": "mm Hg",
              "method": "MPBPWIN Mod-Grain"
            },
            {
              "value": 3.65e-06,
              "unit": "Pa",
              "method": "MPBPWIN Mod-Grain"
            }
          ],
          "water_solubility": {
            "value": 4.341,
            "unit": "mg/L at 25 deg C",
            "method": "WSKOW v1.42",
            "input_log_kow": 3.47,
            "raw_path": "analysis/experiment06/epi_suite/wskowwin_v1.42_celecoxib.dat",
            "initial_kowwin_mpbpwin_summary_did_not_include_this_property": true
          },
          "reported_experimental_database_melting_point": {
            "value": 158,
            "unit": "deg C",
            "note": "EPI output labels this experimental database value; not a model prediction and not independently verified here."
          }
        },
        "initial_summary_water_solubility": null,
        "followup_note": "The initial KOWWIN/MPBPWIN summary did not include water solubility; a later WSKOW v1.42 follow-up produced the current estimate above. No KOWWIN or MPBPWIN rerun occurred."
      },
      "discovery_studio": {
        "status": "VISUALIZATION_CAPTURE_VERIFIED",
        "raw_path": "analysis/experiment06/experiment06_results.json",
        "image": "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
        "calculations": [],
        "limitation": "Full structure viewport figures are available. They show existing RDKit ETKDGv3/MMFF visualization conformers; no optimization or accessibility analysis was performed. The initial clipped screenshot is retained under initial_capture.",
        "initial_capture": {
          "status": "partial_visualization_capture_frame_incomplete",
          "image": "analysis/experiment06/figures/discovery_studio_2025_cpk_view_evidence.png",
          "limitation": "Client capture confirms the CPK view attempt but the molecule is clipped by viewport framing; do not use as a complete report structure image."
        },
        "figure_paths": [
          "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
          "analysis/experiment06/figures/discovery_studio_celecoxib_viewport.png",
          "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
          "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png",
          "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_fit.png",
          "analysis/experiment06/figures/ds_intermediate_fit.png"
        ]
      },
      "experiment05_yield_data": {
        "status": "exploratory_only_no_valid_target_yield",
        "raw_path": "analysis/experiment05/EXPERIMENT05_REPORT.md",
        "metrics": "analysis/experiment05/drfp_rf_metrics.json",
        "accepted_ai_yield_percent": {
          "AIZ-R01-S01": null,
          "AIZ-R01-S02": null
        }
      },
      "episuite_experiment05": {
        "status": "downloaded_but_not_executed_security_gate",
        "raw_path": "analysis/experiment05/software_security_review.json"
      },
      "experiment06_harnesses": {
        "status": "partial_cli_only_no_model_comparison",
        "raw_path": "analysis/experiment06/experiment06_results.json"
      },
      "experiment06": {
        "status": "partial_laptop_followup_with_wskowwin_and_complete_ds_visuals",
        "raw_path": "analysis/experiment06/experiment06_results.json",
        "report_path": "analysis/experiment06/EXPERIMENT06_REPORT.md",
        "figure_paths": [
          "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
          "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
          "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png",
          "analysis/experiment06/epi_suite/wskowwin_result_screen.png"
        ]
      },
      "episuite_wskowwin": {
        "status": "INFERENCE_VERIFIED",
        "raw_path": "analysis/experiment06/experiment06_results.json",
        "report_path": "analysis/experiment06/epi_suite/wskowwin_original_output_copy.txt",
        "figure_paths": [
          "analysis/experiment06/epi_suite/wskowwin_result_screen.png"
        ],
        "prediction": {
          "value": 4.341,
          "unit": "mg/L at 25 deg C",
          "method": "WSKOW v1.42",
          "input_log_kow": 3.47,
          "raw_path": "analysis/experiment06/epi_suite/wskowwin_v1.42_celecoxib.dat",
          "previously_not_run": true
        }
      },
      "discovery_studio_followup": {
        "status": "VISUALIZATION_CAPTURE_VERIFIED",
        "raw_path": "analysis/experiment06/experiment06_results.json",
        "report_path": "analysis/experiment06/EXPERIMENT06_REPORT.md",
        "figure_paths": [
          "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
          "analysis/experiment06/figures/discovery_studio_celecoxib_viewport.png",
          "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
          "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png",
          "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_fit.png",
          "analysis/experiment06/figures/ds_intermediate_fit.png"
        ],
        "calculations": [],
        "limitation": "Existing RDKit visualization conformers only; no optimization or accessibility analysis."
      },
      "experiment07": {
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
          "analysis/experiment07/harnesses/evaluation_rubric.csv"
        ],
        "figure_paths": [
          "analysis/experiment07/figures/approach_accessibility_summary.png",
          "analysis/experiment07/figures/reaction_center_approach_vectors_3d.png",
          "analysis/experiment07/figures/epi_s01_temperature_mp_comparison.png",
          "analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_result_screen.png",
          "analysis/experiment07/figures/4-methylacetophenone_atom_indices.png",
          "analysis/experiment07/figures/ethyl_trifluoroacetate_atom_indices.png",
          "analysis/experiment07/figures/diketone_atom_indices.png",
          "analysis/experiment07/figures/4-sulfamidophenylhydrazine_atom_indices.png"
        ],
        "notes": "Figures are indexed by path and hash in report_bundle.json. The accessibility figures are RDKit/Python, not Discovery Studio results."
      },
      "experiment08": {
        "status": "partial",
        "raw_path": "analysis/experiment08/experiment08_results.json",
        "report_path": "analysis/experiment08/EXPERIMENT08_REPORT.md",
        "evidence_paths": [
          "analysis/experiment08/figure_manifest.json"
        ],
        "figure_paths": [
          "analysis/experiment08/figures/askcos_temperature_epi_mp_comparison.png",
          "analysis/experiment08/figures/reaction_center_atom_mapping.png",
          "analysis/experiment08/figures/celecoxib_full_two_step_route.png",
          "analysis/experiment07/figures/reaction_center_approach_vectors_3d.png",
          "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
          "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
          "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png"
        ],
        "notes": "New highlighted atom figure and the complete two-step report scheme are RDKit 2D depictions derived from saved structures/reaction SMILES; the route scheme is a report artifact, not new chemical inference. Experiment06 images are prior Discovery Studio Client figures. On the user-resumed Experiment08 retry the Client loaded the six-entry SDF, but its Graphics viewport stayed black; no new DS reaction-center views were produced. No AI yields accepted. Screenshot paths and SHA-256 are recorded in discovery_studio_retry.json; raw PNG captures are archived but are not treated as report figures."
      }
    },
    "supplementary_figures": [
      {
        "path": "analysis/experiment06/epi_suite/celecoxib_epiw_summary_original.png",
        "sha256": "f3ea21e75ab3a636e61f0300a5392f7a1716647de79a452014d5231b10c80a9a",
        "bytes": 47371
      },
      {
        "path": "analysis/experiment06/epi_suite/wskowwin_result_screen.png",
        "sha256": "3cc9af42789f9bea7b4df677384f61f13ca79e8f59732ca5677780dd414213f1",
        "bytes": 38743
      },
      {
        "path": "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
        "sha256": "bf08c464f9291a09f6d5dc0431e80835c6a86da369111ebabbf169178dadb8cb",
        "bytes": 115841
      },
      {
        "path": "analysis/experiment06/figures/discovery_studio_celecoxib_viewport.png",
        "sha256": "151524b731c23c49fdaaac6293b33135de515ceacf39afff8c9b683875d84cdd",
        "bytes": 325976
      },
      {
        "path": "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
        "sha256": "9cfa9d9fe51b50d6474630e414fba47ad247413ba81a9069fd9ac18b5fb77557",
        "bytes": 68461
      },
      {
        "path": "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png",
        "sha256": "53c36d5260e9bc02d191429fe4b0a3e86096643b9415d2e9de190129a19b0f47",
        "bytes": 71549
      },
      {
        "path": "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_fit.png",
        "sha256": "07c11822babfb48e02d5e2fa154bce71892a3eabad53660c51d3a9f11b8a2a20",
        "bytes": 256526
      },
      {
        "path": "analysis/experiment06/figures/ds_intermediate_fit.png",
        "sha256": "96da85b01897e016811e3e1e27ca26d75f767e07ec67afcc9db4f53e0e8c2ab2",
        "bytes": 270985
      },
      {
        "path": "analysis/experiment07/figures/4-methylacetophenone_atom_indices.png",
        "sha256": "9e568cef6bb44e87253eec63266d1e21035c9754514669b437b582cf80e3d838",
        "bytes": 33687
      },
      {
        "path": "analysis/experiment07/figures/4-sulfamidophenylhydrazine_atom_indices.png",
        "sha256": "f28dd401b42b9675ec707cc02e70bd36d66bffc8f3fba27135495d4f271f4054",
        "bytes": 44296
      },
      {
        "path": "analysis/experiment07/figures/approach_accessibility_summary.png",
        "sha256": "a6fdc8fd2ea610eee52814f5bebfe697f397b12baee08df54fc19ea851137a18",
        "bytes": 113398
      },
      {
        "path": "analysis/experiment07/figures/diketone_atom_indices.png",
        "sha256": "258233535642012953928b2c9c27a3b5f2264f6086b3fe4b30d93ab875bcf5bb",
        "bytes": 46854
      },
      {
        "path": "analysis/experiment07/figures/epi_s01_temperature_mp_comparison.png",
        "sha256": "efadba97070c7313b89041ee6f9c3d406fccbe69ec9da25527a2471a7bf92ab4",
        "bytes": 43466
      },
      {
        "path": "analysis/experiment07/figures/ethyl_trifluoroacetate_atom_indices.png",
        "sha256": "fb04b314f306642d7343a816f606047ae8b8b33e58ba0a357070efde2da9954b",
        "bytes": 36405
      },
      {
        "path": "analysis/experiment07/figures/reaction_center_approach_vectors_3d.png",
        "sha256": "3502d6d3b506cc0a777da65031d72dfba8a643390e46b02d5ac287fb5b0c9cb3",
        "bytes": 348436
      },
      {
        "path": "analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_result_screen.png",
        "sha256": "b671d756c12eebe71333ae85e39d2bc70ddc29089232d18971255b1fbaa6d116",
        "bytes": 96463
      },
      {
        "path": "analysis/experiment08/figures/askcos_temperature_epi_mp_comparison.png",
        "sha256": "2e749a5adc5980746adc67327c4d5df7c5a04d16158ef76b3be107db4587a342",
        "bytes": 108591
      },
      {
        "path": "analysis/experiment08/figures/celecoxib_full_two_step_route.png",
        "sha256": "cc053693d5365fb777e2bb47adb13ee85839004a34ee0a6f4fc5ff52e50f1fbe",
        "bytes": 252437
      },
      {
        "path": "analysis/experiment08/figures/reaction_center_atom_mapping.png",
        "sha256": "83234215ed3b646ad3014049053529aa584f88723d58efa45354bba9b584ba55",
        "bytes": 81018
      }
    ]
  },
  "target_evidence": [
    {
      "path": "skill/synthesis-report/references/celecoxib-evidence.md",
      "target_id": "celecoxib",
      "sha256": "76178bc509ee1c25c1d3ee3a840345b7e0ff8e9db34cac71b8ee5607ad4cb14a",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "# Celecoxib 보고서 근거 및 검토 메모\n\n아래는 이 target에만 적용하는 근거 안내이며 보고서 본문 초안이 아니다. 기존 실험 기록에서 발췌한 설명은 탐색적 검토 메모로 취급하고, 최종 수치는 연결된 원본을 우선한다.\n\n- FDA 최초 승인: 1998-12-31, NDA 20-998, Celebrex (celecoxib). 공식 출처는 FDA CDER Approval Package 원 승인서 PDF https://www.accessdata.fda.gov/drugsatfda_docs/nda/98/20998AP_appltr.pdf 및 FDA가 후속 행정 기록에서 승인일을 명시한 문서 https://www.accessdata.fda.gov/drugsatfda_docs/nda/2002/20-998S009_Celebrex_admincorres_P6.pdf (문서 p. 21; 2026-12-17 확인)이다. 이번 브라우저 검증에서 원 PDF의 텍스트 추출은 되지 않아, 승인일과 NDA 번호는 FDA 후속 공식 기록의 서술과 대조했다. 승인 연도와 출시 연도를 구분한다.\n- PubChem CID 2662 구조 식별: 분자식 C17H14F3N3O2S, 분자량 381.4 g/mol, InChIKey RZEKVGVHFLEQIL-UHFFFAOYSA-N, canonical SMILES `CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F`. 출처 https://pubchem.ncbi.nlm.nih.gov/compound/2662 (2026-12-17 확인). 저장된 target/route 구조를 RDKit으로 분자식과 InChIKey 대조한다. canonical SMILES 표기 순서가 다를 때는 문자열이 아니라 구조 식별자로 판단한다.\n- 기준 문헌: Scholtz C, Riley DL. “Improved batch and flow syntheses of the nonsteroidal anti-inflammatory COX-2 inhibitor celecoxib.” *React. Chem. Eng.* 2021, 6, 138–146. DOI 10.1039/D0RE00346H. 출판사 원문 https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h (2026-12-17 확인). 단계별 문헌 조건과 분리수율은 `literature/celecoxib_baseline.json` 및 통합 run의 원본 결과에 별도로 기록되며, 정확한 단계 연결은 그 원본을 우선한다.\n- 모델 논문/데이터 출처는 범용 `docs/SOURCES.md`, `skill/synthesis-report/references/models.md`, `config/model_sources.json`에서 확인한다. 코드 저장소 인용은 실제 사용 소스 revision과 체크포인트를 대신하지 않으며, 대상 적용 가능성은 이 run의 원본 평가로 별도 판단한다.\n- S01은 케톤 α-H 제거→enolate→에스터 carbonyl 친핵성 공격→사면체 중간체→ethoxide 이탈→β-dicarbonyl 탈양성자화 및 후처리이다. 문헌의 sodium 1.4당량으로 in situ 생성한 sodium ethoxide를 단순 염기 촉매로 부르지 않는다. S02 비대칭 diketone의 위치이성질체 가능성과 CF3 전자효과, 두 질소의 차이를 정성적으로 논의하되 위치선택성을 계산으로 입증했다고 쓰지 않는다.\n- 합성 경로 절에 검증된 단계별 forward SMILES로 RDKit 2D 반응식을 생성하여 실제 삽입한다. S01 출발물질→diketone, S02 diketone+hydrazine hydrochloride→Celecoxib가 모두 보여야 한다. 원자 강조 그림이나 3D CPK로 대체 금지. 염산염 표기는 원본과 일치시킨다. R01–R05 원본 tree에서 실제 구조/변환 및 배제 이유를 확인하고 모르는 내용은 추정하지 않는다.\n- 상위 AiZynthFinder tree 원본 대조: R01은 β-diketone과 sulfamidophenylhydrazine을 stock 전구체로 반환하는 1단계 pyrazole 고리 형성 제안이며 문헌의 S02와 대응한다. R02는 같은 β-diketone 연결성을 enol tautomer로 표현했고 탐색 점수도 R01과 같으므로 독립적인 실험 경로로 세지 않는다. R03은 acetophenone·ethyl trifluoroacetate·hydrazine에서 Celecoxib로 가는 여러 구조 변환을 단일 retrosynthesis edge에 묶어 실제 단계 수와 조건이 검증되지 않았다. R04는 N–aryl 연결 절단으로 보이는 N–H pyrazole과 p-fluorobenzenesulfonamide를, R05는 p-bromobenzenesulfonamide를 제안한다. 이는 가능한 결합 전략의 가설일 뿐, 두 route에 독립적인 forward 반응/조건 검증이 없어서 대표 경로에서 제외한다. 구조와 점수는 `raw/aizynthfinder/route_reactions.json`, 최종 선택은 `results.json`을 우선한다.\n- 조건 top3 모두 유지하고 단계별 우선 검토 후보와 이유를 명시한다. S01 ASKCOS 3순위 및 Parrot 3순위는 각각 산·염기 중화 우려 감소 및 enolate 형성 가능성 관점에서 검토하되 저온·용매·수분 한계를 함께 논의한다. S02 양 모델 1순위의 ethanol 일치와 온도/산 조건 한계를 비교한다. 최적 조건이나 실험 성공으로 단정하지 않는다.\n- Experiment05 detailed audit, internal holdout, and domain metrics are resolved in the section below. Distinguish flawed official splits from internal holdout and retain null AI yields plus both existing plots.\n- MOPAC은 Experiment02 초기값과 Experiment03 후속 최저 GNORM을 물질별로 비교한다. 원본값은 E02→E03-best 순으로 Celecoxib 6.35967→0.59832, 4-methylacetophenone 0.30596→0.24989, ethyl trifluoroacetate 0.88204→0.41486, diketone 1.26959→0.50798, hydrazine 9.28653→1.34845, HCl 1.80826→1.80826 kcal mol⁻¹ Å⁻¹이다. 어느 것도 GNORM≤0.1을 충족하지 않는다. HCl은 개선으로 표시하지 않는다. 생성열/궤도/전하/GNORM은 동일 실행 시도의 값만 묶는다. SCF 수렴, 정상 종료, 기하 최적화 기준을 각각 구분한다.\n- EPI log S는 log10(S/(1 mol/L))로 무차원이다. 4.341 mg/L→−4.944 검산. 내부 DB 참고값은 추정값과 구분하고 4-methylacetophenone MP 7.85°C 대 DB 28°C 차이를 논의한다. 저온 후보의 용해·혼합·물질전달 가능성, ester 휘발 가능성을 순물질 추정값의 한계 내에서 설명한다. Celecoxib BP 추정값은 열분해 없는 가열 가능성을 뜻하지 않는다. 자유 염기와 염산염 구분 유지.\n- 실제 ASKCOS 온도 그림은 점과 수직 기준선인지 원본을 보고 캡션을 작성한다. DS 세 CPK 그림은 단일 conformer의 aryl/CF3/sulfonamide, 두 carbonyl, 두 질소 주변 구조를 정성적으로 설명한다. DS 계산으로 과장하지 않는다. RDKit carbonyl 접근만 Bürgi–Dunitz 107°이고 α-C 및 hydrazine N은 결합 벡터합 반대 방향 근사이다. 2.5Å probe aryl C5 1.781/3.297Å, CF3 C8 2.666/2.666Å를 원본과 대조하고 방향별 기하학적 차이를 설명하되 반응 속도·위치선택성을 단정하지 않는다.\n- 문헌 DOI 10.1039/D0RE00346H의 제목/저널/권/페이지/조건을 원문 대조한다. FDA, SynthEx, DRFP 방법론 및 실제 데이터셋, 모델 원논문을 확인 가능한 범위에서 인용한다. 공식 벤치마크와 자체 평가를 구분하며 확인되지 않은 성능·서지를 만들지 않는다.\n\n\n## 2차 보고서 검토 — 필수 대상별 검증\n- Pyrazole N1=4-sulfamoylphenyl, C3=CF3, C5=4-methylphenyl, C4=H. S02는 기존 sulfonamide를 보존하고 pyrazole을 형성한다. 구조와 SMILES 대조 필수. 기작과 위치선택성은 정성적 해석으로 제한.\n- SMILES Cl 및 [ClH]는 중성 HCl, [Cl-]는 chloride, [Cl]은 중성 원자. 구조 의미와 실험 역할/당량 불확실성을 분리한다. free base + [ClH]는 염산염의 분리 성분 표현이며 별도 첨가 산 또는 염의 짝산으로 단정하지 않는다. Parrot empty reagents는 입력 염산염 부재를 뜻하지 않는다.\n- 문헌 sodium 1.4당량으로 in situ NaOEt 생성, 생성물 탈양성자화와 후처리 구분. 문헌 직접 보고 전체 batch 수율 90%, 20h는 원문 확인 후 인용하며 제한 반응물 기준이 다른 단계 수율 단순 곱셈 금지.\n- ASKCOS S01 raw top 1–3 temperatures are 270.73196086585517, 269.9738682568073, 268.1166935920715 K, corresponding to −2.418039, −3.176132, −5.033306 °C. The 2nd raw value is not 270.00 K. Methanol is absent from rank 1 and present at rank 2; Cl is absent from rank 3. S02 raw temperatures are 301.81007832884785, 299.1054120361805, 298.6392867565155 K (=28.660078, 25.955412, 25.489287 °C). Scores are neither probabilities nor yields. Do not treat agent amounts as validated stoichiometry. See the raw responses under raw/conditions/askcos_context_recommender/AIz-R01-LITEXP and Parrot top3 CSVs under raw/parrot.\n- DRFP Exp05: jablonkagroup/uspto_yield revision 6dc5f59536eb7fa882bce73f3e3361452a2d2da0, 공식 세 split 각 12188행 동일, 총 36564행; 유효 train 11955, 내부 9564/2391 seed42. 필터, label 정의, RF 및 fingerprint 설정, baseline 정의 원본 확인. 공식 split 결함과 내부 holdout 구분. SMARTS 근사 반응군 95/14, 최대 Tanimoto 0.274/0.386, MAE/RMSE/R² 및 baseline 모두 본문에 포함. drfp_holdout_vs_baseline.png 및 drfp_domain_support.png 실제 삽입.\n- MOPAC reporting includes same-attempt heat of formation/HOMO/LUMO/gap as well as GNORM. Exact E02→E03 values and interpretation limits are in the section below. Discuss atom charges only where atom mapping is demonstrated.\n- EPI KOWWIN 산출 logKow와 WSKOWWIN 사용자 입력 구분. 내부 DB 포함 표를 모두 추정값이라 쓰지 않는다. S01 온도 그림의 실제 점과 수직 기준선 확인, 없는 ester/문헌 온도 표시 주장 금지. MP 추정 7.85 vs DB28 차이, ester 휘발, S02 ethanol 환류/압력 및 염산염 용해성은 원문 확인 범위에서 논의. 순물질 MP/BP로 용액 상태 확정 금지.\n- DS 표시 모드는 기록과 실제 이미지 대조, 불확실하면 3D 구조 화면으로 표현. 세 그림에서 aryl/CF3/carbonyl/두 N의 환경 정성 해석. RDKit 전체 그래프의 모든 반응 중심을 캡션에 반영하고 reaction_center_approach_vectors_3d.png 실제 삽입. aryl 방향 차이와 CF3 두 방향 중앙값 동일의 의미 설명. 위치선택성 단정 금지.\n- 기준 문헌 서지 및 조건 DOI 원문 대조. 모델 원논문과 데이터셋 revision은 확인된 서지만 인용. 문헌 염기 당량, 온도, 용해성, 위치선택성 관찰을 실제 원문 확인 후 AI 후보 평가에 연결.\n\n## 독립 원본 대조 결과 — 최신 내용 검수 계약 보충\n\n아래 정밀 수치는 연결된 Experiment 원본에서 다시 읽은 파생 검수 메모다. 원본 파일은 수정하지 않았다. 본문 수치 및 표는 반드시 bundle에 연결된 원본을 최종 대조한다.\n\n### 구조 및 염소 표기\n- Celecoxib 저장 SMILES의 pyrazole 결합은 p-tolyl이 C5, CF3가 C3, p-sulfamoylphenyl이 N1에 연결되고 C4가 H인 구조와 일치한다. RDKit 분자식은 C17H14F3N3O2S다. S02는 arylhydrazine의 sulfonamide를 보존한다. 이는 구조 검증이고 생성 위치선택성의 기작 증명은 아니다.\n- RDKit은 `Cl`과 `[ClH]`를 모두 중성 HCl 그래프로 표준화하고, `[Cl-]`는 음전하 chloride, `[Cl]`은 중성 단일 염소 원자로 해석한다. 실험 투입 역할/당량은 SMILES 그래프만으로 정하지 않는다. ASKCOS S02 원본은 `[ClH]`를 reactant로 포함한다. Parrot 원본 reaction SMILES는 `Cl`을 포함하고 조건 CSV에는 Cl 필드가 나타나므로 ASKCOS와 species 표현이 같다고 쓰지 않는다. 빈 reagent 필드는 reactant 입력을 지우지 않는다.\n\n### 조건 원본 정밀값\n- ASKCOS S01 top 1–3 (temperature K / 환산 °C / score): 270.73196086585517 / −2.418039 / 0.03480021; 269.9738682568073 / −3.176132 / 0.03012143; 268.1166935920715 / −5.033306 / 0.01423248. 2순위는 270.00 K가 아니다. 기존 표/설명에 `270.00 K`가 있으면 원본상 269.973868 K로 정정한다. Methanol은 1순위에 없고 2순위에만 있다. Cl은 1·2순위에 있으며 3순위에는 없다.\n- ASKCOS S02 top 1–3: 301.81007832884785 / 28.660078 °C / score 0.28865942; 299.1054120361805 / 25.955412 °C / 0.03330038; 298.6392867565155 / 25.489287 °C / 0.03227581.\n- Parrot S01 score −2.2676, −2.5014, −2.9515 (top 1–3); top-1 solvent CCOCC/reagent Cl and C[O-].[Na+]; top-2 solvent COC(C)(C)C/reagents Cl and C[O-].[Na+]; top-3 solvent C1CCOC1/base [H-].[Na+]. Parrot S02 scores −1.2558, −2.1196, −2.5905; top-1 CCO solvent and empty reagent fields, top-2 CCO plus Cl reagent, top-3 CO solvent and empty reagent fields. These are fields as exported; no Parrot temperature was supplied. Neither model score is a probability or yield, and ASKCOS numeric agent amounts are not experimentally validated stoichiometry.\n- Sources: `raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/response.json`, matching S02; `raw/parrot/AIZ-R01-S01.top3.csv`, matching S02.\n\n### DRFP Experiment05 수치\n- Dataset `jablonkagroup/uspto_yield` revision `6dc5f59536eb7fa882bce73f3e3361452a2d2da0`; train/validation/test have 12,188 rows each and identical reaction-label records (36,564 total). Official split metrics are invalid for independent generalization assessment. Train split has 11,955 valid/filter-passing rows; internal seed-42 split is 9,564/2,391. `yield` is the mean of CalculatedYield and TextMinedYield; labels can exceed 100. Exploratory labels were constrained to [0,100]. DRFP is 2,048-bit; RF settings are 120 trees, max depth 20, min leaf 3, sqrt features, two jobs. Internal holdout MAE 19.9857102 percentage points, RMSE 23.8305928, R² 0.0782459. Train-mean baseline: MAE 20.9479256, RMSE 24.8300645, R² −0.0006936. Coarse SMARTS screens found 95 Claisen and 14 pyrazole-cyclocondensation rows; maximum DRFP Tanimoto was 0.274/0.386 for S01/S02. This does not justify target yield adoption; both accepted AI yields remain null. Cite `analysis/experiment05/uspto_yield_audit.json`, `drfp_rf_metrics.json`, `drfp_domain_summary.json` and insert the existing `drfp_holdout_vs_baseline.png` and `drfp_domain_support.png`.\n\n### MOPAC same-attempt values\n- The tuple order below is heat of formation (kcal mol⁻¹) / HOMO / LUMO / gap (eV) / GNORM (kcal mol⁻¹ Å⁻¹). E02→E03 best: Celecoxib −173.31626/−9.477/−1.319/8.158/6.35967 → −173.21660/−9.488/−1.318/8.170/0.59832; 4-methylacetophenone −37.40077/−9.810/−0.720/9.090/0.30596 → −37.32308/−9.808/−0.717/9.091/0.24989; ethyl trifluoroacetate −250.89123/−11.948/−0.610/11.338/0.88204 → −250.89355/−11.947/−0.610/11.337/0.41486; diketone −220.72638/−9.945/−1.157/8.788/1.26959 → −221.68246/−9.953/−1.133/8.820/0.50798; hydrazine free base −60.33245/−8.858/−0.546/8.312/9.28653 → −60.62200/−8.839/−0.583/8.256/1.34845; HCl −36.23526/−11.744/2.561/14.305/1.80826 (no retry). E03 is an attempted geometry improvement; GNORM 0.1 remains unmet for every reported species. Keep normal termination and SCF convergence separate from geometry convergence. Do not infer reaction barriers or yields. Atomic charge values should be assigned to a reaction center only when atom correspondence is independently established; otherwise report that mapping limit.\n- Sources: `analysis/experiment02/mopac/parsed/mopac_results.json`, `analysis/experiment03/mopac_best_results.json`, and the linked original outputs/ARC files.\n\n### 문헌 검증 범위 및 산출물 제한\n- Scholtz C, Riley DL, “Improved batch and flow syntheses of the nonsteroidal anti-inflammatory COX-2 inhibitor celecoxib,” *Reaction Chemistry & Engineering* 2021, 6, 138–146, DOI 10.1039/D0RE00346H. Publisher text reports S01 1.0 eq 4-MAP, 1.1 eq ETFA, 1.4 eq sodium in absolute ethanol, RT, 3 h, isolated quantitative yield after workup; S02 1.1 eq diketone/1.0 eq hydrazine hydrochloride, 0.08 M in absolute ethanol, 80 °C, 17 h, isolated 90%. Authors explicitly report the optimized batch process total reaction time 20 h and overall isolated yield 90%. Do not multiply isolated stage yields. FDA subsequent official administrative record states initial Celebrex approval on 1998-12-31, NDA 20-998; the original approval PDF is retained as a direct source but its text was not extractable in this check. PubChem identity remains subject to the saved CID 2662 entry and RDKit structure check.\n- EPI, DS, and RDKit conclusions must follow the experiment records and image captions. Do not describe a DS display mode beyond what the saved capture/provenance confirms. Do not equate EPI internal database matches with independent measured values, hydrazine free base with its hydrochloride, or geometric accessibility descriptors with rate/regioselectivity.\n\n#### MOPAC reaction-center charge mapping checked from atom order\nThe Experiment02 starting SDF and Experiment03 best-geometry SDF retain the same atom-symbol order for the compared structures; the paired MOPAC charge CSV atom indices are 1-based. In the S01 4-methylacetophenone SDF atom 1 is the α-methyl carbon (−0.659719 e in E02; −0.659809 e in E03) and atom 2 is carbonyl carbon (+0.659558; +0.658777). Ethyl trifluoroacetate carbonyl carbon is atom 4 (+0.587135; +0.587136). In the diketone, atom 6 is the aryl-side carbonyl carbon (+0.646661; +0.652541), and atom 9 is the CF3-side carbonyl carbon (+0.557753; +0.560169). In 4-sulfamidophenylhydrazine, atom 1 is terminal N (−0.432766; −0.430976) and atom 2 is aryl-bound N (−0.328477; −0.324624). These are MOPAC net atomic charges from different, incompletely optimized input/retry geometries; use only as qualitative electronic descriptors with model/geometry limits, not as acidity, nucleophilicity, mechanism proof, barriers or yields. Evidence: `analysis/experiment02/mopac/preparation_v4/starting_structures_mmff94/`, `analysis/experiment03/mopac_best_arc_geometries_partial.sdf`, `analysis/experiment02/mopac/parsed/mopac_atomic_charges.csv`, and `analysis/experiment03/mopac_best_atomic_charges.csv`.\n\n\n## 3차 보고서(16쪽) 오류 방지용 대상별 판정표 — 필수, 이전 모호한 표현보다 우선\n이 절은 본문 복사용 초안이 아니라 검산 기준이다. 원본과 충돌하면 원본을 확인하고 차이를 기록한다.\n- S02 생성물 연결성: terminal NH2 유래 N2는 CF3-side carbonyl 유래 C3와, aryl-bound N1은 aryl-side carbonyl 유래 C5와 결합한다. 가능한 기작은 말단 N의 CF3-side 첨가/축합, 다른 N의 고리화 및 탈수이다. 실제 시간 순서나 regioselectivity는 입증되지 않았다. aryl-side에 말단 N이 결합하여 그대로 목표물이 된다는 설명, 탈알코올화 설명은 FAIL. S01과 S02 이탈기를 혼동하지 않는다.\n- ASKCOS 숫자 amount 필드: 원본 필드명과 숫자를 그대로 표시할 수 있으나 검증된 당량이라는 근거가 없으므로 eq/당량으로 변환하거나 문헌 당량과 비교하지 않는다. 문헌 당량은 별도 표에만 표시. S02 [ClH] reactant는 염산염 분리 표현이며 별도 산 첨가 추천으로 단정 금지.\n- EPI 필수 5종 MP/BP (°C, 추정): 4-methylacetophenone 7.85/209.72; ethyl trifluoroacetate −85.17/60.16; β-diketone 56.47/268.17; hydrazine free base 131.93/351.92; Celecoxib 212.62/500.04. Exp06–08 원본 대조 후 표에 모두 포함. DB MP 28 및 158은 별도 참고값. S01 −5.03~−2.42°C < 4-MAP MP 7.85 및 DB28: 순물질 고체 예상, 액체라고 쓰면 FAIL. ETFA는 MP와 BP 사이, 문헌 25°C에서도 순물질 액체 예상; 휘발/혼합 가능성만 논의. S02 25.49~28.66°C < diketone MP56.47: 순물질 고체 예상; 문헌 80°C는 MP보다 높음. 용액 용해/석출/반응성 확정 금지. Hydrazine free base 수치로 HCl salt 상태 판단 금지. Celecoxib는 S02 생성물이지 S01 출발물질 아님. BP는 열분해 안정성 근거 아님. logS 무차원.\n- RDKit Exp07: 2.5Å probe의 최근접 비결합 중원자 거리 중앙값 1.781/3.297Å는 S02 β-diketone aryl-side carbonyl C5 두 방향, 2.666/2.666Å는 같은 분자의 CF3-side carbonyl C8 두 방향(0-based RDKit). S01 4-MAP α-C 또는 carbonyl에 이 수치 배정 금지. 4-MAP에 CF3 없음. MOPAC 1-based atom6/9와 RDKit 0-based C5/C8 구분. 실제 원본에서 conformer 수/선택 기준/거리 정의 확인. carbonyl만 107° Bürgi–Dunitz, α-C와 hydrazine N은 결합벡터합 반대 방향 근사. 방향 차이는 기하학적 관찰이지 속도/선택성 증명 아님.\n- MOPAC: 위 same-attempt 표와 charge mapping을 사용하여 S01 α-C/ester carbonyl, S02 두 carbonyl/두 N의 전자 환경을 각각 비교한다. E02와 E03 값을 섞지 않고 전하의 실행 ID와 원자 번호 명시. 중성 ketone HOMO로 enolate 형성 평형을 증명하거나 전체 LUMO로 특정 원자 친전자성을 확정하지 않는다. 전하와 기하학적 지표가 다른 방향을 시사할 수 있음을 논의하고 결론을 유보한다. GNORM 단위 kcal/(mol·Å). 단순 수치표+한계 반복만으로 분석 충족 처리 금지.\n- DRFP: BH 전용 XGBoost와 Exp05 USPTO Random Forest를 별도 행/절로 설명. 위 RF 설정과 label 정의, 필터, split, baseline, 성능 모두 유지. fingerprint radius=3/min_radius=0/rings 포함 여부는 코드 대조. 그림 holdout은 MAE/RMSE 막대만, R²는 표에서 확인; domain 그림은 SMARTS 표본 수와 최대 Tanimoto이지 분포가 아니다.\n- DS 세 그림의 실제 표시 모드 확인, 불확실하면 3D 구조 화면. diketone carbonyl 주변 및 hydrazine 두 N의 공간적 환경을 정성 관찰하고 별도 RDKit 결과와 연결. DS 정량 계산을 했다고 쓰지 않는다. Pi 버전 확인과 Feynman help/version timeout을 구분하고 원본 확인.\n- S01 온도 그림은 가로축 온도/MP, 세 점과 4-MAP 추정 MP7.85 및 DB MP28 수직선이다. 문헌25/80°C 선이 있다고 쓰지 않는다. 다른 그림도 실제 픽셀/축/범례 확인. 전체 2D 경로 그림과 원자 매핑 그림은 역할이 다르다.\n- 단계별 종합 논의: S01 조건 후보 우선순위+염기/산 중화+저온 물성+전자 환경+문헌 비교; S02 EtOH 일치+온도 차이+염 형태+두 carbonyl 전하/방향별 접근성+문헌 비교. 각 단계 AI 수율 null 및 실험 미검증을 연결하여 판단한다. 기존 산염기 문헌 분석은 용매와 출처 확인 후 활용. 새 실험 금지.\n"
    }
  ],
  "evidence": [
    {
      "path": "analysis/experiment02/condition_candidates_comparison.csv",
      "sha256": "68145b407c905d870fed819897a988715ca3e035bef37d4e78cc95447345398b",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "route_id,step_id,model_id,rank,score_name,score_original,temperature_original,temperature_unit_original,temperature_c,catalyst,solvents_smiles_or_name,solvents_interpretation,reagents_smiles_or_name,agents_raw,agents_interpretation,model_score_note\nAIz-R01-LITEXP,AIZ-R01-S01,parrot,1,scores,-2.2676,,,,,CCOCC,diethyl ether,Cl; C[O-].[Na+],CCOCC; Cl; C[O-].[Na+],diethyl ether; RDKit neutral HCl representation (source role unclear); sodium methoxide,Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S01,parrot,2,scores,-2.5014,,,,,COC(C)(C)C,MTBE,Cl; C[O-].[Na+],COC(C)(C)C; Cl; C[O-].[Na+],MTBE; RDKit neutral HCl representation (source role unclear); sodium methoxide,Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S01,parrot,3,scores,-2.9515,,,,,C1CCOC1,THF,[H-].[Na+],C1CCOC1; [H-].[Na+],THF; sodium hydride,Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S02,parrot,1,scores,-1.2558,,,,,CCO,ethanol,,CCO,ethanol,Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S02,parrot,2,scores,-2.1196,,,,,CCO,ethanol,Cl,CCO; Cl,ethanol; RDKit neutral HCl representation (source role unclear),Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S02,parrot,3,scores,-2.5905,,,,,CO,methanol,,CO,methanol,Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S01,askcos_context_recommender,1,score,0.03480020978320285,270.73196086585517,K,-2.4180391341448058,[],,,,CC(=O)c1ccc(C)cc1; CCOC(=O)C(F)(F)F; Cl; COC(C)(C)C; CO[Na],CC(=O)c1ccc(C)cc1; CCOC(=O)C(F)(F)F; RDKit neutral HCl representation (source role unclear); MTBE; sodium methoxide representation,Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S01,askcos_context_recommender,2,score,0.030121426603923297,269.9738682568073,K,-3.176131743192684,[],,,,CC(=O)c1ccc(C)cc1; CCOC(=O)C(F)(F)F; CO; Cl; COC(C)(C)C; CO[Na],CC(=O)c1ccc(C)cc1; CCOC(=O)C(F)(F)F; methanol; RDKit neutral HCl representation (source role unclear); MTBE; sodium methoxide representation,Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S01,askcos_context_recommender,3,score,0.014232483170678153,268.1166935920715,K,-5.033306407928478,[],,,,CC(=O)c1ccc(C)cc1; CCOC(=O)C(F)(F)F; COC(C)(C)C; CO[Na],CC(=O)c1ccc(C)cc1; CCOC(=O)C(F)(F)F; MTBE; sodium methoxide representation,Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S02,askcos_context_recommender,1,score,0.28865941850984633,301.81007832884785,K,28.660078328847874,[],,,,Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1; NNc1ccc(S(N)(=O)=O)cc1; [ClH]; CCO,Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1; NNc1ccc(S(N)(=O)=O)cc1; hydrogen chloride; ethanol,Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S02,askcos_context_recommender,2,score,0.03330038195842342,299.1054120361805,K,25.95541203618052,[],,,,Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1; NNc1ccc(S(N)(=O)=O)cc1; [ClH]; CCO; CCOC(C)=O,Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1; NNc1ccc(S(N)(=O)=O)cc1; hydrogen chloride; ethanol; ethyl acetate,Original model score; not a yield or calibrated experimental success probability.\nAIz-R01-LITEXP,AIZ-R01-S02,askcos_context_recommender,3,score,0.03227580546155031,298.6392867565155,K,25.489286756515526,[],,,,Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1; NNc1ccc(S(N)(=O)=O)cc1; [ClH]; CCO; O,Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1; NNc1ccc(S(N)(=O)=O)cc1; hydrogen chloride; ethanol; water,Original model score; not a yield or calibrated experimental success probability.\n"
    },
    {
      "path": "analysis/experiment02/mopac/parsed/mopac_results.json",
      "sha256": "c365b2ce21bf596761ad8a2365773b34c30f4d1136b9d75d48c7f7111c592068",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"experiment02-mopac-results-v1\",\n  \"keyword_line\": \"PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q)\",\n  \"interpretation_note\": \"SCF completion and normal job termination are separate from meeting the requested GNORM=0.1 geometry criterion. Electronic descriptors are not yields or activation barriers.\",\n  \"results\": [\n    {\n      \"structure_id\": \"celecoxib\",\n      \"record\": 1,\n      \"formula\": \"C17H14F3N3O2S\",\n      \"canonical_smiles\": \"Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n      \"formal_charge_as_sdf\": 0,\n      \"mopac_version\": \"23.2.6\",\n      \"hamiltonian\": \"PM6\",\n      \"solvent_model\": \"COSMO\",\n      \"dielectric_eps\": 78.4,\n      \"heat_of_formation_kcal_mol\": -173.31626,\n      \"homo_eV\": -9.477,\n      \"lumo_eV\": -1.319,\n      \"homo_lumo_gap_eV\": 8.158000000000001,\n      \"gradient_norm_kcal_mol_A\": 6.35967,\n      \"gradient_norm_per_atom_kcal_mol_A\": 1.00555,\n      \"gnorm_target\": 0.1,\n      \"gnorm_target_met\": false,\n      \"scf_converged\": true,\n      \"optimization_termination_note\": \"Herbert's test reported satisfied\",\n      \"job_ended_normally\": true,\n      \"mopac_arc_geometry_present\": true,\n      \"arc_atom_order_matches_input_sdf\": true,\n      \"mopac_wall_clock_seconds\": 32.172,\n      \"process_elapsed_seconds\": 32.766,\n      \"process_exit_code\": 0,\n      \"mopac_bz_used\": false,\n      \"pka\": null,\n      \"pka_note\": \"not applicable; the course O-H protocol was not applied\",\n      \"input_path\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\01_celecoxib_retry_output_q\\\\01_celecoxib.mop\",\n      \"input_sha256\": \"3f0987bb2ec30e38c0ebaaf640e131dc4cc546eca8d5dbe04e73a4df73232ad9\",\n      \"output_sha256\": \"a90ff83701118a3a432021e4fa69ddbfdecdf6f1c1cd92d8c9bdf670e9b985e8\",\n      \"arc_sha256\": \"a18b73d08bcb94eabf4615deed4b9cb52d7d667eef0e073470edad919f673b76\",\n      \"output_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\01_celecoxib_retry_output_q\\\\01_celecoxib.out\",\n      \"arc_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\01_celecoxib_retry_output_q\\\\01_celecoxib.arc\"\n    },\n    {\n      \"structure_id\": \"4-methylacetophenone\",\n      \"record\": 2,\n      \"formula\": \"C9H10O\",\n      \"canonical_smiles\": \"CC(=O)c1ccc(C)cc1\",\n      \"formal_charge_as_sdf\": 0,\n      \"mopac_version\": \"23.2.6\",\n      \"hamiltonian\": \"PM6\",\n      \"solvent_model\": \"COSMO\",\n      \"dielectric_eps\": 78.4,\n      \"heat_of_formation_kcal_mol\": -37.40077,\n      \"homo_eV\": -9.81,\n      \"lumo_eV\": -0.72,\n      \"homo_lumo_gap_eV\": 9.09,\n      \"gradient_norm_kcal_mol_A\": 0.30596,\n      \"gradient_norm_per_atom_kcal_mol_A\": 0.06841,\n      \"gnorm_target\": 0.1,\n      \"gnorm_target_met\": false,\n      \"scf_converged\": true,\n      \"optimization_termination_note\": null,\n      \"job_ended_normally\": true,\n      \"mopac_arc_geometry_present\": true,\n      \"arc_atom_order_matches_input_sdf\": true,\n      \"mopac_wall_clock_seconds\": 2.273,\n      \"process_elapsed_seconds\": 3.446,\n      \"process_exit_code\": 0,\n      \"mopac_bz_used\": false,\n      \"pka\": null,\n      \"pka_note\": \"not applicable; the course O-H protocol was not applied\",\n      \"input_path\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\02_4_methylacetophenone\\\\02_4_methylacetophenone.mop\",\n      \"input_sha256\": \"7fb2bfc9a070a82e7938331365e5f5d5af0ac4abb388373ee90ac3b55eb822e9\",\n      \"output_sha256\": \"82f7c93de7514982c3ca6c49ecb10d543c3c2651cfe487a1d4d1f2e2d0fb4a87\",\n      \"arc_sha256\": \"c1faa97179e0d7eef51afcfde54f134b59987f3048aa9562e4352d49717093ac\",\n      \"output_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\02_4_methylacetophenone\\\\02_4_methylacetophenone.out\",\n      \"arc_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\02_4_methylacetophenone\\\\02_4_methylacetophenone.arc\"\n    },\n    {\n      \"structure_id\": \"ethyl trifluoroacetate\",\n      \"record\": 3,\n      \"formula\": \"C4H5F3O2\",\n      \"canonical_smiles\": \"CCOC(=O)C(F)(F)F\",\n      \"formal_charge_as_sdf\": 0,\n      \"mopac_version\": \"23.2.6\",\n      \"hamiltonian\": \"PM6\",\n      \"solvent_model\": \"COSMO\",\n      \"dielectric_eps\": 78.4,\n      \"heat_of_formation_kcal_mol\": -250.89123,\n      \"homo_eV\": -11.948,\n      \"lumo_eV\": -0.61,\n      \"homo_lumo_gap_eV\": 11.338000000000001,\n      \"gradient_norm_kcal_mol_A\": 0.88204,\n      \"gradient_norm_per_atom_kcal_mol_A\": 0.23574,\n      \"gnorm_target\": 0.1,\n      \"gnorm_target_met\": false,\n      \"scf_converged\": true,\n      \"optimization_termination_note\": null,\n      \"job_ended_normally\": true,\n      \"mopac_arc_geometry_present\": true,\n      \"arc_atom_order_matches_input_sdf\": true,\n      \"mopac_wall_clock_seconds\": 1.563,\n      \"process_elapsed_seconds\": 2.454,\n      \"process_exit_code\": 0,\n      \"mopac_bz_used\": false,\n      \"pka\": null,\n      \"pka_note\": \"not applicable; the course O-H protocol was not applied\",\n      \"input_path\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\03_ethyl_trifluoroacetate\\\\03_ethyl_trifluoroacetate.mop\",\n      \"input_sha256\": \"3b84a02325d7d53be2359cbb69ea8455dd8aed30314d139a2edc02166bbd8b0f\",\n      \"output_sha256\": \"56dbb806e1a2c84d38e6ea83d7b4618d6dba257e5501d19fb194ab260967cc9a\",\n      \"arc_sha256\": \"a404d7e4acac2e3f21f706db8d6bdb5045f34648cf0eaa2ec4c072282ff56a65\",\n      \"output_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\03_ethyl_trifluoroacetate\\\\03_ethyl_trifluoroacetate.out\",\n      \"arc_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\03_ethyl_trifluoroacetate\\\\03_ethyl_trifluoroacetate.arc\"\n    },\n    {\n      \"structure_id\": \"4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione\",\n      \"record\": 4,\n      \"formula\": \"C11H9F3O2\",\n      \"canonical_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n      \"formal_charge_as_sdf\": 0,\n      \"mopac_version\": \"23.2.6\",\n      \"hamiltonian\": \"PM6\",\n      \"solvent_model\": \"COSMO\",\n      \"dielectric_eps\": 78.4,\n      \"heat_of_formation_kcal_mol\": -220.72638,\n      \"homo_eV\": -9.945,\n      \"lumo_eV\": -1.157,\n      \"homo_lumo_gap_eV\": 8.788,\n      \"gradient_norm_kcal_mol_A\": 1.26959,\n      \"gradient_norm_per_atom_kcal_mol_A\": 0.25392,\n      \"gnorm_target\": 0.1,\n      \"gnorm_target_met\": false,\n      \"scf_converged\": true,\n      \"optimization_termination_note\": null,\n      \"job_ended_normally\": true,\n      \"mopac_arc_geometry_present\": true,\n      \"arc_atom_order_matches_input_sdf\": true,\n      \"mopac_wall_clock_seconds\": 2.305,\n      \"process_elapsed_seconds\": 3.489,\n      \"process_exit_code\": 0,\n      \"mopac_bz_used\": false,\n      \"pka\": null,\n      \"pka_note\": \"not applicable; the course O-H protocol was not applied\",\n      \"input_path\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\04_diketone\\\\04_diketone.mop\",\n      \"input_sha256\": \"7abdc5741f26451bf29a3f7756015f205ba1d3a887b6498e6fc7bcfb79368ea4\",\n      \"output_sha256\": \"d9064a896bd2efe586aa3e1de676577ed584d77eb025d9d8ba7c7f862123516a\",\n      \"arc_sha256\": \"d930dc49dbab7f036c04b705157aded2fa5b801eb4f039da34bdf18a0ae0b19b\",\n      \"output_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\04_diketone\\\\04_diketone.out\",\n      \"arc_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\04_diketone\\\\04_diketone.arc\"\n    },\n    {\n      \"structure_id\": \"4-sulfamidophenylhydrazine\",\n      \"record\": 5,\n      \"formula\": \"C6H9N3O2S\",\n      \"canonical_smiles\": \"NNc1ccc(S(N)(=O)=O)cc1\",\n      \"formal_charge_as_sdf\": 0,\n      \"mopac_version\": \"23.2.6\",\n      \"hamiltonian\": \"PM6\",\n      \"solvent_model\": \"COSMO\",\n      \"dielectric_eps\": 78.4,\n      \"heat_of_formation_kcal_mol\": -60.33245,\n      \"homo_eV\": -8.858,\n      \"lumo_eV\": -0.546,\n      \"homo_lumo_gap_eV\": 8.312000000000001,\n      \"gradient_norm_kcal_mol_A\": 9.28653,\n      \"gradient_norm_per_atom_kcal_mol_A\": 2.02649,\n      \"gnorm_target\": 0.1,\n      \"gnorm_target_met\": false,\n      \"scf_converged\": true,\n      \"optimization_termination_note\": null,\n      \"job_ended_normally\": true,\n      \"mopac_arc_geometry_present\": true,\n      \"arc_atom_order_matches_input_sdf\": true,\n      \"mopac_wall_clock_seconds\": 0.82,\n      \"process_elapsed_seconds\": 1.397,\n      \"process_exit_code\": 0,\n      \"mopac_bz_used\": false,\n      \"pka\": null,\n      \"pka_note\": \"not applicable; the course O-H protocol was not applied\",\n      \"input_path\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\05_hydrazine\\\\05_hydrazine.mop\",\n      \"input_sha256\": \"663966f7146df8cb9fd80db7c89bfa7e1cb2f99b91688a433590e50de100f454\",\n      \"output_sha256\": \"3e8e79e74e81b193d69a2adc18c695ec698d952d1a5eef65ec01e0661b2d895e\",\n      \"arc_sha256\": \"b9a64969eed29ada5f30ca800aaabd750d49202f476e5e54ed35530087459f2e\",\n      \"output_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\05_hydrazine\\\\05_hydrazine.out\",\n      \"arc_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\05_hydrazine\\\\05_hydrazine.arc\"\n    },\n    {\n      \"structure_id\": \"hydrogen chloride\",\n      \"record\": 6,\n      \"formula\": \"HCl\",\n      \"canonical_smiles\": \"Cl\",\n      \"formal_charge_as_sdf\": 0,\n      \"mopac_version\": \"23.2.6\",\n      \"hamiltonian\": \"PM6\",\n      \"solvent_model\": \"COSMO\",\n      \"dielectric_eps\": 78.4,\n      \"heat_of_formation_kcal_mol\": -36.23526,\n      \"homo_eV\": -11.744,\n      \"lumo_eV\": 2.561,\n      \"homo_lumo_gap_eV\": 14.305,\n      \"gradient_norm_kcal_mol_A\": 1.80826,\n      \"gradient_norm_per_atom_kcal_mol_A\": 1.27863,\n      \"gnorm_target\": 0.1,\n      \"gnorm_target_met\": false,\n      \"scf_converged\": true,\n      \"optimization_termination_note\": null,\n      \"job_ended_normally\": true,\n      \"mopac_arc_geometry_present\": true,\n      \"arc_atom_order_matches_input_sdf\": true,\n      \"mopac_wall_clock_seconds\": 0.508,\n      \"process_elapsed_seconds\": 1.478,\n      \"process_exit_code\": 0,\n      \"mopac_bz_used\": false,\n      \"pka\": null,\n      \"pka_note\": \"not applicable; the course O-H protocol was not applied\",\n      \"input_path\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\06_hcl\\\\06_hcl.mop\",\n      \"input_sha256\": \"a9e6a28329bfe0f6242aa7c50227a7faf93caf8211adc409f951c8d15aae12f0\",\n      \"output_sha256\": \"2a55c5668e4626410cf5ed96e65c1e1411cc5232854e4a7262b9b426a6953965\",\n      \"arc_sha256\": \"cc87db7ae809244b47c5978c9d932cb5b511d6d581c24570d154c2d02680df43\",\n      \"output_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\06_hcl\\\\06_hcl.out\",\n      \"arc_relpath\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment02\\\\mopac\\\\calculations\\\\06_hcl\\\\06_hcl.arc\"\n    }\n  ]\n}\n"
    },
    {
      "path": "analysis/experiment02/structure_validation.json",
      "sha256": "104f7f8dcb9b49e2b06f3e949786c4a7d616efc3caea1f09d1d7fa53d6c6566e",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"tool\": \"RDKit\",\n  \"tool_version\": \"2023.09.6\",\n  \"input_smiles\": \"CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F\",\n  \"canonical_smiles\": \"Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n  \"molecular_formula\": \"C17H14F3N3O2S\",\n  \"inchikey\": \"RZEKVGVHFLEQIL-UHFFFAOYSA-N\",\n  \"expected_formula\": \"C17H14F3N3O2S\",\n  \"expected_inchikey\": \"RZEKVGVHFLEQIL-UHFFFAOYSA-N\",\n  \"formula_match\": true,\n  \"inchikey_match\": true,\n  \"validated_at_local\": \"2026-12-14\"\n}\n"
    },
    {
      "path": "analysis/experiment02/yield_model_assessment.json",
      "sha256": "b58c115d21d74a20df3cb49aea070780d19309eedfbfaf23fd2a7e31385565d4",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"rxn_yields\": {\n    \"source_revision\": \"d9e6b87ce1b881978490d68bfc00021e3b48127a\",\n    \"checkpoint\": \"uspto_milligram_random_test_epochs_2_pretrained_randomized/checkpoint-30204-epoch-2\",\n    \"checkpoint_pytorch_model_sha256\": \"89f5151910977bc8a0065608cde00b51bfc53d7dab34e8039b389c282008af7d\",\n    \"checkpoint_file_hash_manifest\": \"yieldbert_checkpoint_files.sha256\",\n    \"source\": \"https://github.com/rxn4chemistry/rxn_yields\",\n    \"task_data\": \"USPTO patent milligram-scale yield subset; raw yield entered as percent, then scaled_yield=calc_yield/100; training script standardizes train labels with that exact random-split train mean and sample std; seed 42.\",\n    \"checkpoint_scaler\": \"No matching scaler values stored in checkpoint model_args.json or local checkpoint metadata; matching milligram random train split is absent locally.\",\n    \"public_data_source_status\": \"Documented IBM Box URL https://ibm.ent.box.com/v/uspto-yields-data was checked; it returned HTTP 404 during the earlier read-only check. Dataset was not downloaded.\",\n    \"raw_standardized_predictions\": {\n      \"AIZ-R01-S01\": 0.00802888534963131,\n      \"AIZ-R01-S02\": 0.006726166699081659\n    },\n    \"accepted_yield_percent\": {\n      \"AIZ-R01-S01\": null,\n      \"AIZ-R01-S02\": null\n    },\n    \"domain_applicability\": \"unknown / not validated for Claisen condensation or pyrazole cyclocondensation; no numeric yield claim adopted.\",\n    \"inverse_standardization\": \"not performed; do not substitute whole-dataset or other checkpoint statistics.\"\n  },\n  \"drfp\": {\n    \"source_revision\": \"f3b713446a3c869d56d1f40ae4884e5ade796c83\",\n    \"source\": \"https://github.com/reymond-group/drfp\",\n    \"fingerprint\": \"2048-bit DRFP generation is a feature representation, not yield prediction.\",\n    \"available_regressor\": \"buchwald-hartwig-xgb-model.json; local pretrained model limited to Buchwald-Hartwig coupling and out of domain for both selected route steps.\",\n    \"checkpoint_sha256\": \"fb3180492262c0c331b59c64f605b9a2aefb7a219dbede18cc94fc7b942464b5\",\n    \"astra_zeneca_data\": \"Local AZ ELN dataset and feature pickles are training data/features; repository instructions generate features and train the AZ regressor. No pretrained broad-domain AZ regressor found in the existing artifacts; no training performed.\",\n    \"accepted_yield_percent\": {\n      \"AIZ-R01-S01\": null,\n      \"AIZ-R01-S02\": null\n    }\n  },\n  \"literature_yields_percent_not_ai\": {\n    \"AIZ-R01-S01\": 100,\n    \"AIZ-R01-S02\": 90\n  },\n  \"interpretation\": \"AI yield missing/out-of-domain is not 0%; literature isolated yields remain separate evidence.\"\n}\n"
    },
    {
      "path": "analysis/experiment05/EXPERIMENT05_REPORT.md",
      "sha256": "af59907fc0e159b0e806e59f632ab88733f1691a0225f2bfc50c7e15b5055f9a",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "# Experiment05 notebook follow-up — 2026-12-14\n\n## Scope\n\nResumed the existing Celecoxib run without rerunning AiZynthFinder, ASKCOS, Parrot, SynthEx, or MOPAC. No package, model checkpoint, or new environment was installed. API calls were not made.\n\n## USPTO yield dataset\n\nDownloaded the three `raw_data` Parquet files from the pinned Hugging Face revision `6dc5f59536eb7fa882bce73f3e3361452a2d2da0`. All expected byte sizes and recorded SHA-256 values matched. Total source data: 14,327,237 bytes; 36,564 records (12,188 per named split). The data remains outside the repository and handoff ZIP because the dataset card says CC0 while the parent ChemPile-LIFT record says CC BY-NC-SA 4.0; provenance is unresolved, so this use is restricted to local academic, non-commercial analysis and no source rows or fitted model weights are redistributed.\n\nAll 36,564 reaction SMILES parsed with RDKit (100%). No missing yield values. `yield` equals the arithmetic mean of `CalculatedYield` and `TextMinedYield`; labels are percentage points and are patent-text-derived/noisy, not experimental ground truth. 699/36,564 labels are outside 0–100%. The official train/validation/test reaction inputs and label values are identical row-for-row (12,188 repeated rows per split), so their official held-out metrics are leakage-contaminated and unusable. Each split has no within-split duplicate after canonicalization.\n\nCoarse SMARTS screen, using only the train split: 95 Claisen-like rows and 14 pyrazole cyclocondensation-like rows. These are candidate counts, not expert annotations. The local DRFP 2048-bit/Tanimoto top-neighbor maxima were 0.274 for S01 and 0.386 for S02.\n\nA limited CPU RandomForest was fitted on 11,955 valid train-split rows with yields in [0,100], and evaluated on a new seeded (42) internal random 80:20 holdout (9,564/2,391). Test metrics were MAE 19.99, RMSE 23.83, R² 0.078; train-mean baseline MAE 20.95, RMSE 24.83, R² -0.001. The modest improvement and sparse target-class coverage do not support target-specific yields. **No numerical DRFP yield is adopted for S01 or S02; both remain null.** Fit/predict took 5.79 s; DRFP extraction took 286.95 s. CPU only, two RF workers. Fingerprint matrix size was about 23.35 MiB; sampled process working set was 61.6–82.6 MiB, not a guaranteed peak.\n\n## Yield-BERT\n\nThe existing raw standardized outputs remain 0.0080288853 (S01) and 0.0067261667 (S02). The exact checkpoint-training split/scaler and inverse transform were not recovered, and the newly downloaded derived dataset is not the matching Yield-BERT milligram data. Valid yield percentages remain null.\n\n## EPA EPI Suite downloads — execution withheld\n\nDownloaded only the EPA-linked v4.11 self-extracting EXE and July 2017 update ZIP (sizes and SHA-256 in `download_verification.json`). No official SHA-256 was published in the cited EPA page. The EXE is Authenticode `NotSigned`; the ZIP was not extracted. AhnLab V3 Lite service is running, but no fresh scan outcome could be confirmed from local logs; the Windows Defender API reports disabled. Therefore, the EXE was not extracted or run, the ZIP was not extracted, and installation/MPBPWIN inference were not attempted. A separate user decision is required to proceed despite unsigned/unverifiable files, and a scan result should first be supplied. The EPA source itself does not establish harmlessness.\n\n## Discovery Studio and harnesses\n\nNo BIOVIA registration or personal data was submitted. The official Visualizer download remains registration-gated; actual installer size/signature were not available without that step. Full-product system requirement sources are not enough to confirm the free Visualizer on Windows 11 Home. No download/install was attempted.\n\nPi and Feynman npm package-to-upstream links are official, but the professor's lecture source was not present locally, so exact course identity could not be verified. No package was downloaded or installed. No Solar Pro 4 or other model calls were made because cost, quota, and provider mapping remain unverified; reserve usage for final report generation.\n\n## Storage and deliverables\n\nC: free space before downloads was 198.72 GiB; after the three Parquet files and EPI pair it was 198.60 GiB, above the 100 GiB floor. Dataset analysis and CPU computation ran in existing Python 3.11.18 environments. Details, scripts, hashes, and limitations are in the adjacent JSON files. The final Solar Pro 4 report was not written.\n\n## Source references\n\n- Dataset and displayed CC0 label: https://huggingface.co/datasets/jablonkagroup/uspto_yield\n- Parent dataset license provenance: https://huggingface.co/datasets/jablonkagroup/chempile-lift\n- Yield-BERT/USPTO data exploration and scale-specific train/test preparation: https://rxn4chemistry.github.io/rxn_yields/uspto_data_exploration/\n- EPA official EPI Suite v4.11 distribution, terms and installation instructions: https://www.epa.gov/tsca-screening-tools/download-epi-suitetm-estimation-program-interface-v411\n- BIOVIA Visualizer download and registration page: https://discover.3ds.com/discovery-studio-visualizer-download\n- BIOVIA 2023 SP1 system requirements: https://www.3ds.com/fileadmin/PRODUCTS-SERVICES/BIOVIA/PDF/biovia-system-requirements-discovery-studio-2023.pdf\n\n## Figures\n\n- `drfp_holdout_vs_baseline.png` compares the exploratory holdout MAE/RMSE with the train-mean baseline.\n- `drfp_domain_support.png` shows only coarse reaction-class counts and nearest-neighbor similarity; it contains no yield predictions.\n"
    },
    {
      "path": "analysis/experiment05/software_security_review.json",
      "sha256": "82bfa993acbb369d2d28e2d51ac55c0f45a098ee9b9a08ce939f8e035cd66e59",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"experiment05-software-security-review-v1\",\n  \"epi_suite\": {\n    \"source_official_page\": \"https://www.epa.gov/tsca-screening-tools/download-epi-suitetm-estimation-program-interface-v411\",\n    \"official_published_checksum\": false,\n    \"authenticode_status\": \"NotSigned\",\n    \"authenticode_signer\": null,\n    \"ahnlav3_service\": \"V3 Service / AhnLab V3 Lite Service: Running\",\n    \"ahnlav3_detection_event_for_these_files\": \"not confirmed; scanned existing local AhnLab logs (0 filename/threat matches, log mtimes precede download), absence is not a clean-scan result\",\n    \"microsoft_defender_status\": \"AntivirusEnabled=False; RealTimeProtectionEnabled=False\",\n    \"admin_context\": \"current account was not elevated in prior inspection; not tested by launching installer\",\n    \"default_install_dir_exists\": false,\n    \"exe_execution\": false,\n    \"exe_extraction\": false,\n    \"zip_extraction\": false,\n    \"install\": false,\n    \"decision\": \"withhold execution: no official checksum and unsigned installer; real-time AhnLab scan outcome unavailable. Request separate user approval after providing these findings. Do not infer harmlessness from EPA origin.\"\n  },\n  \"discovery_studio_visualizer\": {\n    \"status\": \"not_downloaded\",\n    \"registration_page\": \"https://discover.3ds.com/discovery-studio-visualizer-download\",\n    \"account_or_personal_data_submitted\": false,\n    \"installer_size_or_signature\": \"not accessible without gated download; not obtained\",\n    \"support_note\": \"latest freely downloadable Visualizer version/requirements were not unambiguously established from official docs; Discovery Studio 2023 SP1 client requirements exclude Windows 11 Home, while newer 2025 full-product overview lists Windows 10/11 64-bit without edition detail; current Visualizer Windows Home support remains unconfirmed\",\n    \"decision\": \"no registration, download, or execution; use school workstation and confirm Visualizer-specific system requirements\"\n  },\n  \"pi_feynman\": {\n    \"status\": \"not_installed\",\n    \"npm_prefix_install_authorized_only_after_identity_check\": true,\n    \"official_package_repository_linkage\": \"confirmed from project and npm metadata previously inspected\",\n    \"course_slide_identity\": \"not verifiable because the lecture slide/source file was absent in the local workspace\",\n    \"decision\": \"no npm download/install; request the professor slide/source or explicit confirmation that these exact packages are intended\"\n  },\n  \"solar_pro4\": {\n    \"status\": \"not_called\",\n    \"reason\": \"provider mapping, entitlement, price and remaining quota unverified; reserve usage for final report\"\n  }\n}\n"
    },
    {
      "path": "analysis/experiment06/EXPERIMENT06_REPORT.md",
      "sha256": "9f043fe02c95ac3e055ba7ed92ec2dce2b32d9c24e49b95618a56f600f9cd802",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "# Experiment06 — 노트북 후속 분석 및 보고서 준비\n\n## 범위와 원칙\n\nExperiment06은 기존 통합 실행 `celecoxib-20261214-experiment01-askcos-local`의 후속 기록이다. 기존 AiZynthFinder, ASKCOS, Parrot, Yield-BERT, DRFP, SynthEx 및 MOPAC 추론을 반복하지 않았다. 이번 단계에서 Solar Pro 4를 호출하거나 최종 보고서를 작성하지 않았다.\n\n## Discovery Studio — initial capture\n\nBIOVIA Discovery Studio 2025 Client 25.1.0.24284를 기존 설치 경로에서 실행하고 `school_handoff/structures/celecoxib_route_structures_3d.sdf`의 6개 구조를 열었다. 이 SDF 좌표는 시각화를 위해 RDKit ETKDGv3/MMFF로 생성한 conformer이며 MOPAC 최적화 좌표가 아니다. 3D Graphics 뷰와 CPK 표시를 확인했다.\n\n초기 저장 화면은 분자가 뷰포트에서 잘려 있어 완전한 구조 그림으로 사용할 수 없었다. 이 상태는 아래 후속 작업에서 전체 구조 그림을 저장하기 전의 역사적 캡처다. 결합 접근성, 분자 물성 또는 다른 계산은 수행하지 않았다.\n\n## EPI Suite\n\n기존 EPA EPI Suite 설치 프로그램을 일반 GUI 절차로 추출한 뒤 `setup.exe`를 실행했다. `setup.exe`의 Authenticode 상태는 `NotSigned`로 기록됐다. 보안 경고, 관리자 권한 요청, Windows 기능 변경 또는 재부팅 요구는 나타나지 않았고 설치 진행창이 정상적으로 완료됐다. 이 작업에서 새로운 백신 검사는 하지 않았고, 백신 설정도 바꾸지 않았다. 프로그램은 `C:\\EPISUITE41`에 설치되었다. 실행된 GUI 제목은 `EPI v4.10`으로, v4.11 설치 파일명만 근거로 실행 버전을 v4.11이라 부르지 않는다.\n\n`C:\\EPISUITE41\\EPIWINNT.exe`에서 Celecoxib SMILES를 입력하고 CALCULATE를 실행했다. 확인 대화상자에서 KOWWIN을 실행했으며 EPI Summary 화면에 KOWWIN v1.68 및 MPBPWIN v1.43 결과가 표시됐다.\n\n| 항목 | EPI 출력 | 구분 |\n|---|---:|---|\n| log Kow | 3.47 | KOWWIN v1.68 추정값 |\n| 끓는점 | 500.04 °C | MPBPWIN v1.43, adapted Stein & Brown 추정값 |\n| 녹는점 | 212.62 °C | MPBPWIN v1.43, weighted MP 평균 추정값 |\n| 증기압 (25 °C) | 1.19×10⁻⁹ mmHg; 1.59×10⁻⁷ Pa | MPBPWIN, modified Grain 추정값 |\n| 과냉각 액체 증기압 (25 °C) | 2.74×10⁻⁸ mmHg; 3.65×10⁻⁶ Pa | MPBPWIN Mod-Grain 추정값 |\n| 물 용해도 | 미산출 | 이 초기 KOWWIN/MPBPWIN 요약에는 없음; WSKOW 후속값은 아래 절 참고 |\n\n화면에는 별도로 `MP (exp database): 158 deg C`가 표시됐다. 이것은 프로그램이 실험 데이터베이스 값으로 표기한 참고값이지 예측값이 아니며, 본 작업에서 외부 실측 문헌으로 독립 검증하지 않았다. 원본 GUI 캡처와 사람이 읽을 수 있는 전사는 `analysis/experiment06/epi_suite/`에 있다. 이 값들은 모두 추정치이며 실험 측정값이나 합성 수율을 의미하지 않는다.\n\n## 하네스 실행 가능성\n\nNode.js v24.18.0 및 npm 11.16.0 환경에서 Pi coding agent 1.10.0과 Feynman 0.5.83을 프로젝트 전용 npm prefix에 설치했다. 설치 스크립트는 `--ignore-scripts`로 비활성화했다. Pi의 `--version` 및 `--help`는 종료 코드 0으로 확인했다. Feynman의 버전은 확인했으나 `--help`가 반환하지 않아 재시도 없이 중단했다. 두 도구 모두 모델/API 호출은 하지 않았다.\n\nSolar Pro 4의 provider 연결, 사용 권한, 비용 및 잔여 한도를 검증하지 않았으므로 하네스 간 동일 모델 비교도 실행하지 않았다. 최종 보고서용 사용량을 보존한다.\n\n## 기존 합성·조건·수율 결과와의 연결\n\n대표 경로 `AIz-R01-LITEXP`는 AiZynthFinder의 pyrazole 형성 단계와 문헌 근거로 확장한 Claisen 단계가 결합된 경로다. 두 단계를 모두 독립적인 AI 자동 탐색 결과로 표현하지 않는다. 단계별 조건은 기존 ASKCOS FP 및 Parrot의 저장된 결과를 사용하며, 각 모델의 점수는 반응 성공 확률이나 수율이 아니다. ASKCOS 원본 온도 단위는 원자료에 보존된 Kelvin과 별도 변환한 섭씨값을 구분한다.\n\nCelecoxib S01/S02에 채택 가능한 AI 수율은 없다. Yield-BERT 원시 출력은 대응하는 학습 split 및 scaler가 확보되지 않아 역표준화할 수 없다. DRFP와 RandomForest 탐색 결과는 데이터 split 간 동일 레코드 중복, 낮은 평가 성능 및 대상 반응과의 제한된 유사성 때문에 Celecoxib 수율로 채택하지 않는다. 두 단계의 AI 수율은 `null`로 유지하며, 문헌 수율 100% 및 90%는 별도 문헌값으로 표시한다.\n\nMOPAC PM6/COSMO의 기존 여섯 구조는 정상 종료 및 SCF 수렴이 관찰됐지만 GNORM 0.1 기준을 충족한 구조가 없다. 에너지·전하·좌표는 계산 로그에 연결된 부분 수렴 결과이며 반응 수율, 반응 장벽 또는 완전 최적화의 증거로 해석하지 않는다. `mopac-bz.exe`는 사용하지 않았다.\n\nSynthEx는 기존 오류와 부분 결과를 보존하고 교수 안내에 따라 추가 API 실행을 하지 않았다. ASKCOS/Parrot/AiZynthFinder 및 MOPAC 실행 결과는 이전 Experiment 기록을 재사용했다.\n\n## 환경 및 자원\n\nExperiment06은 기존 Python 환경을 사용했고 새 Python 환경, 모델 체크포인트 또는 데이터셋을 내려받지 않았다. 기존 컴퓨터 사양은 Windows 11 Home, Intel Core Ultra 5 226V, Intel Arc 130V(CUDA 미지원), 약 15.54 GiB RAM이다. Pi/Feynman 전용 npm prefix는 268,462,269 bytes, npm cache는 190,481,635 bytes다. EPI 추출 폴더는 74,526,720 bytes, 설치 폴더 `C:\\EPISUITE41`은 121,081,717 bytes였으며 작업 후 C: 여유 공간은 약 193.72 GiB였다. EPI 설치 폴더는 프로젝트 workspace 밖이므로 workspace 전용 cleanup 스크립트 대상이 아니다.\n\n## 최종 보고서 작성 준비 상태\n\n기존 실행 자료와 Experiment06 상태를 보고서 bundle 및 Solar Pro 4 요청 파일에 연결한다. `ready_for_report`는 근거 파일과 기록 범위 확인 상태이며, 화학적 타당성이나 모든 추가 분석의 완료를 의미하지 않는다. Solar Pro 4는 Skill과 전체 reference를 읽고 DOCX 본문을 작성해야 한다. 최종 문서 분량은 20쪽 이하이며 DOCX 출력 및 페이지 수·그림 배치를 별도로 검사한다.\n\n이 후속 작업 뒤 남은 선택 항목은 Solar Pro 4의 제공자·사용 권한·비용 상태를 확인한 뒤 진행할 수 있는 동일 모델 하네스 비교뿐이다. Solar Pro 4 보고서 호출은 아직 하지 않았다.\n\n## Experiment06 후속 작업 — WSKOWWIN 및 Discovery Studio 화면 맞춤\n\n이 절은 앞서 저장한 Experiment06 이력에 추가한 후속 기록이다. 기존 KOWWIN 및 MPBPWIN 결과는 재실행하지 않았다.\n\n### 물 용해도: WSKOWWIN\n\n기존 설치본의 `Wskowwin v1.42` 모듈에 Celecoxib SMILES를 넣어 실행했다. 녹는점 입력은 비워 두었고, 기존 KOWWIN v1.68에서 확보한 log Kow 3.47을 사용자 입력값으로 전달했다. 해당 계산에서 KOWWIN을 다시 실행하지 않았다. WSKOWWIN 화면의 계산식은 녹는점이 없을 때 `Log S (mol/L) = 0.796 − 0.854 log Kow − 0.00728 MW + Correction`이며, 적용된 보정 인자는 없다고 표시됐다.\n\n| 출력 | 값 | 단위/조건 | 출처 |\n|---|---:|---|---|\n| 물 용해도 | 4.341 | mg/L, 25 °C | WSKOW v1.42 실제 GUI 출력 |\n| log 물 용해도 | −4.944 | log10(mol/L) | WSKOW v1.42 실제 GUI 출력 |\n\n원본 결과 파일은 `analysis/experiment06/epi_suite/wskowwin_v1.42_celecoxib.dat`이며 SHA-256은 `eef6e726f45e3a0b9d0bfaa92812a23329b817fd538bc65699ef2afcec1cc24d`이다. 화면 증거는 `analysis/experiment06/epi_suite/wskowwin_result_screen.png`에 저장했다. JSON에는 입력 log Kow, 계산식, 단위, 원본 경로 및 해시를 기록했다. 이 값은 log Kow 입력에 의존하는 모델 추정치이며 실험 측정 용해도가 아니다.\n\n### Discovery Studio 구조 이미지\n\n기존 `school_handoff/structures/celecoxib_route_structures_3d.sdf`의 좌표를 사용했다. Celecoxib의 전체 CPK 구조와, 별도 1-구조 뷰에서 `View > Transform > Fit To Screen`으로 맞춘 diketone 및 4-sulfamidophenylhydrazine 중간체를 저장했다. 이미지 목록과 SHA-256은 `experiment06_results.json`의 `discovery_studio_followup.images`에 있다. 이 구조들은 기존 RDKit ETKDGv3/MMFF 시각화 conformer이며 MOPAC 최적화 좌표가 아니다. 프로그램에서는 시각화만 수행했고 계산, 반응성 또는 입체 접근성 분석은 수행하지 않았다.\n\n새 이미지: `analysis/experiment06/figures/discovery_studio_celecoxib_figure.png`, `analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png`, `analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png`. 이 PNG는 Discovery Studio 화면 캡처에서 분자 뷰포트 영역만 자른 그림이며 분자 좌표나 결합은 편집하지 않았다.\n\n![Discovery Studio CPK view of Celecoxib](figures/discovery_studio_celecoxib_figure.png)\n\n![Discovery Studio CPK view of the diketone intermediate](figures/discovery_studio_diketone_intermediate_fit.png)\n\n![Discovery Studio CPK view of 4-sulfamidophenylhydrazine](figures/discovery_studio_sulfamidophenylhydrazine_figure.png)\n\n![WSKOWWIN v1.42 result screen](epi_suite/wskowwin_result_screen.png)\n\n완료 시각(UTC): 2026-12-15T06:38:42+00:00. Solar Pro 4 호출 및 최종 보고서 본문 작성은 수행하지 않았다.\n"
    },
    {
      "path": "analysis/experiment06/epi_suite/celecoxib_epiw_summary_transcription.txt",
      "sha256": "8159533d939184daf1f651452ee0cf584e21c64a7e3e78c551fededfa66a7255",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "EPI Suite GUI raw-output transcription (source: celecoxib_epiw_summary_original.png)\n\nExecuted application window: EPI v4.10\nEstimator modules stated in output: KOWWIN v1.68; MPBPWIN v1.43\nInput SMILES entered:\nCC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F\nOutput canonicalized SMILES shown by EPI:\nCc1ccc(cc1)c2cc(nn2c3ccc(cc3)S(=O)(=O)N)C(F)(F)F\nFormula: C17 H14 F3 N3 O2 S\nMolecular weight: 381.37\n\nKOWWIN estimated log Kow (octanol-water): 3.47\nMPBPWIN estimated boiling point (adapted Stein & Brown method): 500.04 deg C\nMPBPWIN estimated melting point (mean of weighted MP): 212.62 deg C\nMPBPWIN estimated vapor pressure at 25 deg C (modified Grain method):\n  1.19E-009 mm Hg\n  1.59E-007 Pa\nMPBPWIN subcooled liquid vapor pressure at 25 deg C (Mod-Grain method):\n  2.74E-008 mm Hg\n  3.65E-006 Pa\n\nThe EPI summary separately reports “MP (exp database): 158 deg C”. This is an experimental database reference reported by the software, not an EPI estimate and not independently verified here. The physical-property input boxes for water solubility, vapor pressure, Henry constant, log Kow, boiling point, and melting point are blank in the captured summary. Water solubility was not calculated in this run.\n\nThis file is a transcription for searchability. The screenshot is the original GUI output evidence. This run used EPIWINNT.exe from C:\\EPISUITE41; the window and summary identify v4.10, so do not silently relabel this observed execution as v4.11.\n"
    },
    {
      "path": "analysis/experiment06/epi_suite/wskowwin_original_output_copy.txt",
      "sha256": "468de222d81be397e6d332c7fb4be032e2097d2d37f3a226bbc152f2b4dd167b",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "\n                  Water Sol: 4.341 mg/L\n\nSMILES : Cc1ccc(cc1)c2cc(nn2c3ccc(cc3)S(=O)(=O)N)C(F)(F)F\nCHEM   : Celecoxib\nMOL FOR: C17 H14 F3 N3 O2 S1 \nMOL WT : 381.37\n---------------------------------- WSKOW v1.42 Results ------------------------\nLog Kow  (estimated)  :  3.47 \nLog Kow (experimental):  not available from database\nLog Kow used by Water solubility estimates:  3.47 (user entered)\n\nEquation Used to Make Water Sol estimate:\n   Log S (mol/L) = 0.796 - 0.854 log Kow - 0.00728 MW + Correction\n       (used when Melting Point NOT available)\n\n      Correction(s):         Value\n      --------------------   -----\n       No Applicable Correction Factors\n\n   Log Water Solubility  (in moles/L) :  -4.944\n   Water Solubility at 25 deg C (mg/L):  4.341\n\n------------------------------------------------------------------------------\n\n\n"
    },
    {
      "path": "analysis/experiment06/experiment06_results.json",
      "sha256": "1ac32c3189a3cced4ef201a9fe5645eed22b64fce96a4e3f55efc3b037510f54",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"experiment06-results-v1\",\n  \"experiment_id\": \"experiment06\",\n  \"target\": \"Celecoxib\",\n  \"inchikey\": \"RZEKVGVHFLEQIL-UHFFFAOYSA-N\",\n  \"parent_run_id\": \"celecoxib-20261214-experiment01-askcos-local\",\n  \"parent_source_run\": \"Experiment01 integrated run\",\n  \"created_utc\": \"2026-12-14T18:01:03+00:00\",\n  \"workspace_relative_run_path\": \"runs/celecoxib-20261214-experiment01-askcos-local\",\n  \"repository_parent_commit\": \"a7bde2b46139389edfc8dff547136eb0afa5ca88\",\n  \"environment\": {\n    \"os\": \"Windows 11 Home 10.0.26300\",\n    \"cpu\": \"Intel Core Ultra 5 226V\",\n    \"gpu\": \"Intel Arc 130V; CUDA unavailable\",\n    \"ram_total_gib_approx\": 15.54,\n    \"c_drive_free_gib_after\": 193.71,\n    \"experiment06_node_prefix_bytes\": 268462269,\n    \"experiment06_npm_cache_bytes\": 190481635,\n    \"episuite_extract_directory_bytes\": 74526720,\n    \"python\": \"3.11.18\",\n    \"new_python_environment\": false,\n    \"new_data_or_model_downloads\": false\n  },\n  \"discovery_studio\": {\n    \"status\": \"VISUALIZATION_CAPTURE_VERIFIED\",\n    \"product\": \"BIOVIA Discovery Studio 2025 Client\",\n    \"version\": \"25.1.0.24284\",\n    \"executable\": \"C:\\\\Program Files\\\\BIOVIA\\\\Discovery Studio 2025\\\\bin\\\\DiscoveryStudio2025.exe\",\n    \"launch_verified\": true,\n    \"input_sdf\": \"school_handoff/structures/celecoxib_route_structures_3d.sdf\",\n    \"input_entries\": 6,\n    \"input_coordinates\": \"RDKit ETKDGv3/MMFF visualization conformers; not MOPAC optimized coordinates\",\n    \"operations_observed\": [\n      \"SDF opened\",\n      \"3D graphics view shown\",\n      \"CPK display style selected\"\n    ],\n    \"actual_calculations\": [],\n    \"accessibility_analysis\": \"not performed\",\n    \"image\": {\n      \"path\": \"analysis/experiment06/figures/discovery_studio_celecoxib_figure.png\",\n      \"sha256\": \"bf08c464f9291a09f6d5dc0431e80835c6a86da369111ebabbf169178dadb8cb\",\n      \"usable_as_final_structure_figure\": true,\n      \"note\": \"The follow-up images include three complete DS CPK viewport captures; see discovery_studio_followup.images.\"\n    },\n    \"license_or_additional_feature\": \"Existing installed Client launched; no feature unlock or license change was attempted.\",\n    \"initial_capture\": {\n      \"status\": \"partial_visualization_capture_frame_incomplete\",\n      \"image\": {\n        \"path\": \"analysis/experiment06/figures/discovery_studio_2025_cpk_view_evidence.png\",\n        \"sha256\": \"6ea6155ddf13d65bd7fa180e8656867221bb7a05c054b604e1cdcbbc893015e8\",\n        \"usable_as_final_structure_figure\": false,\n        \"limitation\": \"Client capture confirms the CPK view attempt but the molecule is clipped by viewport framing; do not use as a complete report structure image.\"\n      },\n      \"limitation\": \"Client capture confirms the CPK view attempt but the molecule is clipped by viewport framing; do not use as a complete report structure image.\"\n    },\n    \"figure_paths\": [\n      \"analysis/experiment06/figures/discovery_studio_celecoxib_figure.png\",\n      \"analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png\",\n      \"analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png\"\n    ],\n    \"limitation\": \"Visualization only. Existing RDKit ETKDGv3/MMFF conformers were displayed; no optimization, chemistry computation, or accessibility analysis.\"\n  },\n  \"epi_suite\": {\n    \"status\": \"INFERENCE_VERIFIED_PARTIAL_PROPERTY_SCOPE\",\n    \"official_page\": \"https://www.epa.gov/tsca-screening-tools/download-epi-suitetm-estimation-program-interface-v411\",\n    \"installer\": {\n      \"workspace_relative_path\": \"installation/episuite/experiment05-downloads/episetup_v411_3.exe\",\n      \"present\": true,\n      \"bytes\": 73789440,\n      \"sha256\": \"9b1f39d38d2daa5ebc539eccd87acac9d6d12f2a13a67aecb3a8e2d39dfe1b91\",\n      \"previously_verified_record_sha256\": \"9b1f39d38d2daa5ebc539eccd87acac9d6d12f2a13a67aecb3a8e2d39dfe1b91\"\n    },\n    \"update_archive\": {\n      \"workspace_relative_path\": \"installation/episuite/experiment05-downloads/epi_2017_july19_update_files.zip\",\n      \"present\": true,\n      \"bytes\": 19087832,\n      \"sha256\": \"237b878e90a1a0b1990d49e86cfa47c3133b89bab877642be6bbe42555e2e30e\",\n      \"previously_verified_record_sha256\": \"237b878e90a1a0b1990d49e86cfa47c3133b89bab877642be6bbe42555e2e30\"\n    },\n    \"self_extractor_started\": true,\n    \"extraction_completed\": true,\n    \"installation_attempted\": true,\n    \"installation_directory\": \"C:/EPISUITE41\",\n    \"installation_location_outside_workspace\": true,\n    \"installation_tree_bytes\": 121081717,\n    \"installer_sha256\": \"9b1f39d38d2daa5ebc539eccd87acac9d6d12f2a13a67aecb3a8e2d39dfe1b91\",\n    \"setup_exe_sha256\": \"cb33da561a935d338893b2a9a28fc1644f05403e74676b2c3ebf5c4b30bfab96\",\n    \"setup_exe_authenticode_status\": \"NotSigned\",\n    \"application_sha256\": \"f91b9f7ce59c1b855c160b159687d6e4e0197ba25bde9a96affbfddd1f5b9a9a\",\n    \"application\": {\n      \"path\": \"C:/EPISUITE41/EPIWINNT.exe\",\n      \"window_version\": \"EPI v4.10\",\n      \"modules\": {\n        \"KOWWIN\": \"v1.68\",\n        \"MPBPWIN\": \"v1.43\"\n      }\n    },\n    \"model_execution\": true,\n    \"execution_method\": \"EPI Suite GUI: EPIWINNT.exe; Celecoxib SMILES; CALCULATE; confirmed and ran KOWWIN\",\n    \"execution_started_local\": \"2026-12-15 02:34:45 Asia/Seoul\",\n    \"execution_exit_code\": null,\n    \"input_smiles\": \"CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F\",\n    \"input_formula_and_mw_as_reported\": {\n      \"formula\": \"C17H14F3N3O2S\",\n      \"molecular_weight\": 381.37\n    },\n    \"predicted_properties\": {\n      \"log_kow\": {\n        \"value\": 3.47,\n        \"unit\": \"dimensionless\",\n        \"method\": \"KOWWIN v1.68\"\n      },\n      \"boiling_point\": {\n        \"value\": 500.04,\n        \"unit\": \"deg C\",\n        \"method\": \"MPBPWIN v1.43; adapted Stein & Brown\"\n      },\n      \"melting_point\": {\n        \"value\": 212.62,\n        \"unit\": \"deg C\",\n        \"method\": \"MPBPWIN v1.43; mean of weighted MP\"\n      },\n      \"vapor_pressure_25C\": [\n        {\n          \"value\": 1.19e-09,\n          \"unit\": \"mm Hg\",\n          \"method\": \"MPBPWIN modified Grain\"\n        },\n        {\n          \"value\": 1.59e-07,\n          \"unit\": \"Pa\",\n          \"method\": \"MPBPWIN modified Grain\"\n        }\n      ],\n      \"subcooled_liquid_vapor_pressure_25C\": [\n        {\n          \"value\": 2.74e-08,\n          \"unit\": \"mm Hg\",\n          \"method\": \"MPBPWIN Mod-Grain\"\n        },\n        {\n          \"value\": 3.65e-06,\n          \"unit\": \"Pa\",\n          \"method\": \"MPBPWIN Mod-Grain\"\n        }\n      ],\n      \"water_solubility\": {\n        \"value\": 4.341,\n        \"unit\": \"mg/L at 25 deg C\",\n        \"method\": \"WSKOW v1.42\",\n        \"input_log_kow\": 3.47,\n        \"raw_path\": \"analysis/experiment06/epi_suite/wskowwin_v1.42_celecoxib.dat\",\n        \"previously_not_run\": true\n      },\n      \"reported_experimental_database_melting_point\": {\n        \"value\": 158,\n        \"unit\": \"deg C\",\n        \"note\": \"EPI output labels this experimental database value; not a model prediction and not independently verified here.\"\n      }\n    },\n    \"raw_output_path\": \"analysis/experiment06/epi_suite/celecoxib_epiw_summary_original.png\",\n    \"raw_output_sha256\": \"f3ea21e75ab3a636e61f0300a5392f7a1716647de79a452014d5231b10c80a9a\",\n    \"transcription_path\": \"analysis/experiment06/epi_suite/celecoxib_epiw_summary_transcription.txt\",\n    \"transcription_sha256\": \"da2de934fb33597a29792385950cb0f0ae756f0c2e2b514a2fb6a1e2c66b555f\",\n    \"reason\": \"GUI extraction and installation completed without a displayed security warning or administrator prompt; no new antivirus scan was performed. setup.exe was recorded as NotSigned. EPI summary was captured. The observed GUI says EPI v4.10, so it is recorded as observed rather than relabeled v4.11. Only KOWWIN log Kow and the MPBPWIN outputs shown in the summary were collected. Water solubility was not calculated.\",\n    \"manual_action\": null,\n    \"followup_wskowwin\": {\n      \"status\": \"INFERENCE_VERIFIED\",\n      \"program\": \"EPA EPI Suite GUI\",\n      \"suite_window_version\": \"EPI v4.10 (observed)\",\n      \"module\": \"WSKOW v1.42\",\n      \"input_smiles\": \"CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F\",\n      \"temperature_c\": 25,\n      \"melting_point_input\": null,\n      \"log_kow_input\": {\n        \"value\": 3.47,\n        \"unit\": \"dimensionless\",\n        \"source\": \"previously recorded KOWWIN v1.68 result; entered as user value; KOWWIN was not rerun\"\n      },\n      \"output\": {\n        \"value\": 4.341,\n        \"unit\": \"mg/L\",\n        \"basis\": \"water solubility at 25 deg C\"\n      },\n      \"log_solubility\": {\n        \"value\": -4.944,\n        \"unit\": \"log10(mol/L)\"\n      },\n      \"equation_reported\": \"Log S (mol/L) = 0.796 - 0.854 log Kow - 0.00728 MW + Correction; used when melting point is not available\",\n      \"correction_factors\": \"No applicable correction factors\",\n      \"raw_application_output\": {\n        \"path\": \"analysis/experiment06/epi_suite/wskowwin_v1.42_celecoxib.dat\",\n        \"sha256\": \"eef6e726f45e3a0b9d0bfaa92812a23329b817fd538bc65699ef2afcec1cc24d\"\n      },\n      \"bundle_text_copy\": {\n        \"path\": \"analysis/experiment06/epi_suite/wskowwin_original_output_copy.txt\",\n        \"sha256\": \"eef6e726f45e3a0b9d0bfaa92812a23329b817fd538bc65699ef2afcec1cc24d\",\n        \"byte_identical_to_dat\": true\n      },\n      \"screen_evidence\": {\n        \"path\": \"analysis/experiment06/epi_suite/wskowwin_result_screen.png\",\n        \"sha256\": \"3cc9af42789f9bea7b4df677384f61f13ca79e8f59732ca5677780dd414213f1\"\n      },\n      \"completed_utc\": \"2026-12-15T06:38:42+00:00\",\n      \"limitations\": [\n        \"screening estimate, not an experimental measurement\",\n        \"no melting point was supplied\",\n        \"the result depends on the previously obtained log Kow 3.47\",\n        \"no other EPI property module was rerun\"\n      ]\n    }\n  },\n  \"harnesses\": {\n    \"pi\": {\n      \"status\": \"installed_cli_verified_no_model_call\",\n      \"package\": \"@earendil-works/pi-coding-agent\",\n      \"version\": \"1.10.0\",\n      \"npm_integrity\": \"sha512-9300XHCA+1ZeRH8QeDhA2JVKhDhRAtyUZ5/goIzDMy0dfmNH+K4/wtLZczrSy10KyULW3c2a6E8XLmHqr6rArg==\",\n      \"prefix_relative_to_workspace\": \"environments/experiment06-node-prefix\",\n      \"node_version\": \"v24.18.0\",\n      \"npm_version\": \"11.16.0\",\n      \"install_scripts\": \"disabled with --ignore-scripts\",\n      \"version_exit_code\": 0,\n      \"help_exit_code\": 0,\n      \"model_call\": false\n    },\n    \"feynman\": {\n      \"status\": \"installed_version_verified_help_timeout_no_model_call\",\n      \"package\": \"@companion-ai/feynman\",\n      \"version\": \"0.5.83\",\n      \"npm_integrity\": \"sha512-+DVxb0beIH4wPLf97P0mIpRYGKUHE9xxcja8TEewaFYmTm04OhxewqXCzoZoMg8rtcuOo5bnCC22fqw9aZhr7A==\",\n      \"prefix_relative_to_workspace\": \"environments/experiment06-node-prefix\",\n      \"node_version\": \"v24.18.0\",\n      \"install_scripts\": \"disabled with --ignore-scripts\",\n      \"version_exit_code\": 0,\n      \"help_exit_code\": null,\n      \"help_result\": \"did not return during the CLI check; the process was interrupted; no retry\",\n      \"model_call\": false\n    },\n    \"same_model_comparison\": \"not_run; shared model entitlement/cost/quota not verified; preserve Solar Pro 4 budget\"\n  },\n  \"prior_experiments_reused\": [\n    \"Experiment01 path/conditions\",\n    \"Experiment02 yield review and MOPAC\",\n    \"Experiment03 MOPAC retries and reaction review\",\n    \"Experiment04 source audit\",\n    \"Experiment05 USPTO/DRFP audit\"\n  ],\n  \"prior_inference_repeated\": false,\n  \"solar_pro4_called\": false,\n  \"final_report_written\": false,\n  \"outstanding\": [\n    \"Optional same-model harness comparison only after Solar Pro 4 provider, cost, and quota are verified; no model call was made.\"\n  ],\n  \"discovery_studio_followup\": {\n    \"status\": \"VISUALIZATION_CAPTURE_VERIFIED\",\n    \"product\": \"BIOVIA Discovery Studio 2025 Client\",\n    \"version\": \"25.1.0.24284\",\n    \"source_sdf\": \"school_handoff/structures/celecoxib_route_structures_3d.sdf\",\n    \"source_coordinates\": \"Existing RDKit ETKDGv3/MMFF conformers; not MOPAC-optimized coordinates\",\n    \"operations_observed\": [\n      \"opened existing source SDF\",\n      \"used 3D graphics/CPK view\",\n      \"used View > Transform > Fit To Screen on one-entry intermediate views\",\n      \"captured full structures; report figures are cropped viewport regions from application screenshots\"\n    ],\n    \"images\": [\n      {\n        \"compound\": \"Celecoxib\",\n        \"path\": \"analysis/experiment06/figures/discovery_studio_celecoxib_figure.png\",\n        \"sha256\": \"bf08c464f9291a09f6d5dc0431e80835c6a86da369111ebabbf169178dadb8cb\",\n        \"operation\": \"existing six-entry SDF opened; full 3D CPK structure visible in viewport; figure is a crop of the application screenshot\",\n        \"source_capture\": {\n          \"path\": \"analysis/experiment06/figures/discovery_studio_celecoxib_viewport.png\",\n          \"sha256\": \"151524b731c23c49fdaaac6293b33135de515ceacf39afff8c9b683875d84cdd\"\n        }\n      },\n      {\n        \"compound\": \"4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione\",\n        \"path\": \"analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png\",\n        \"sha256\": \"9cfa9d9fe51b50d6474630e414fba47ad247413ba81a9069fd9ac18b5fb77557\",\n        \"operation\": \"existing SDF-derived one-entry view; View > Transform > Fit To Screen\",\n        \"source_capture\": {\n          \"path\": \"analysis/experiment06/figures/ds_intermediate_fit.png\",\n          \"sha256\": \"96da85b01897e016811e3e1e27ca26d75f767e07ec67afcc9db4f53e0e8c2ab2\"\n        }\n      },\n      {\n        \"compound\": \"4-sulfamidophenylhydrazine\",\n        \"path\": \"analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png\",\n        \"sha256\": \"53c36d5260e9bc02d191429fe4b0a3e86096643b9415d2e9de190129a19b0f47\",\n        \"operation\": \"existing SDF-derived one-entry view; View > Transform > Fit To Screen; figure is a crop of the application screenshot\",\n        \"source_capture\": {\n          \"path\": \"analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_fit.png\",\n          \"sha256\": \"07c11822babfb48e02d5e2fa154bce71892a3eabad53660c51d3a9f11b8a2a20\"\n        }\n      }\n    ],\n    \"calculations_performed\": [],\n    \"accessibility_analysis\": \"not performed\",\n    \"limitations\": [\n      \"visual inspection only\",\n      \"no geometry optimization or chemical calculation\",\n      \"images show conformer visualizations and do not validate reactive accessibility\"\n    ],\n    \"completed_utc\": \"2026-12-15T06:38:42+00:00\"\n  }\n}\n"
    },
    {
      "path": "analysis/experiment07/EXPERIMENT07_REPORT.md",
      "sha256": "d1e95b54817e5b87be1506cc1a22a6170ac6cbc799c9a33b2cf64c2acd86bfe6",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "# Experiment07 추가 분석 결과\n\n## 범위와 상태\n\n대상 Celecoxib, 대표 경로 AIz-R01-LITEXP. 기존 Experiment01–06 자료와 추론은 재실행하지 않았다. EPI Suite MPBPWIN 한 구조 실행, 기존 MOPAC 해석, RDKit conformer 접근성 분석, 하네스 비교 준비를 수행했다. Solar Pro 4 호출이나 최종 보고서는 만들지 않았다.\n\n## EPI Suite: MP/BP와 반응 온도\n\n관찰한 EPI GUI는 v4.10, MPBPWIN은 v1.43이다. 4-methylacetophenone(CAS 122-00-9)의 MPBPWIN 추정 MP는 7.85 °C(Joback 6.90 °C, Gold–Ogle 8.79 °C의 평균), 추정 BP는 209.72 °C(Adapted Stein–Brown)다. 출력 상단의 실험 데이터베이스 구조 일치 MP 28 °C 및 BP 226 °C는 프로그램 내 참고값이며, 이 분석에서 별도 문헌 측정값으로 검증하지 않았다. 입력과 원본 출력은 raw/episuite에 보존했다. 아래 화면은 해당 물질의 실제 결과창 캡처다.\n\n![4-methylacetophenone MPBPWIN 결과창](raw/episuite/mpbp_4_methylacetophenone_result_screen.png)\n\nEthyl trifluoroacetate, diketone 중간체와 4-sulfamidophenylhydrazine은 계산 완료 전 결과 확인 모달이 메인 폼을 비활성화해 미산출이다. 세레콕시브의 MP/BP 등 기존 EPI 값과 물 용해도 4.341 mg/L at 25 °C는 Experiment06을 재사용했다.\n\nASKCOS S01 온도 −2.418, −3.176, −5.033 °C는 4-methylacetophenone의 MPBPWIN 추정 MP 및 별도 EPI DB MP 참고값보다 낮다. 순물질이라면 고체일 가능성을 시사하지만, 용매·농도·혼합물·용해도를 반영하지 않아 반응성이나 수율을 단정할 수 없다. S02의 ASKCOS top 3는 25.489–28.660 °C이나 diketone과 hydrazine 물성은 미산출이다. Celecoxib의 MP 추정은 생성물 정보이지 S02 출발물질의 상 상태가 아니다. Parrot은 온도를 제공하지 않는다. 상세 CSV는 epi_temperature_property_comparison.csv, 그림은 figures/epi_s01_temperature_mp_comparison.png. EPI는 screening estimate이며 측정값이 존재할 때 측정값이 우선이다 ([EPA guide](https://www.epa.gov/sites/default/files/2015-05/documents/05.pdf)).\n\n## MOPAC 적용 범위와 염기 적합성\n\n기존 Experiment02 PM6/COSMO/water 출력을 재사용했다. 6개 계산은 SCF 수렴 및 정상 종료했으나 GNORM 0.1은 모두 미달했으므로 좌표를 완전 최적화로 부르지 않는다. 생성열, HOMO/LUMO 및 전하는 반응 장벽이나 수율로 해석하지 않는다.\n\n공식 [MOPAC pKa 문서](https://openmopac.net/Manual/pka.html)의 pKa 방법은 산성 수소가 O에 붙은 경우만 기술한다. S01 C–H와 S02 N–H는 계산하지 않았다. DMSO 산성도 편람에는 p-methylacetophenone pKa 25.2와 methanol 29.0이 제시되어 있어 같은 용매의 비교값으로 methoxide의 α-탈양성자화 가능성을 정성적으로 검토할 수 있다 ([Reich–Bordwell compilation](https://medchem.unistra.fr/fileadmin/upload/DUN/umr7200/SOMP/Documents/pka-compilation-reich-bordwell.pdf)). 자료에서 확인되지 않은 H₂ pKa는 사용하지 않는다. NaH의 강염기성·수소 발생은 일반 반응성에 관한 해석이며 이 값으로 수치화하지 않는다. DMSO 값을 MTBE/MeOH 또는 THF 반응계에 직접 대입하지 않는다. S01의 실제 산성 C–H는 4-methylacetophenone의 α 탄소에 있고, ethyl trifluoroacetate의 CF3 탄소에는 α-H가 없다. Ethyl ester에는 통상 ethoxide가 ester 알콕시기와 대응하며 methoxide에서는 교환 가능성을 점검한다 ([Claisen mechanism reference](https://chemistry.ucr.edu/sites/default/files/2019-10/Chapter18.pdf#page=30)). HCl과 알콕사이드/NaH가 함께 있으면 중화될 수 있으나 모델의 Cl 토큰 역할은 확정되지 않았다.\n\nS02에서는 적은 산이 carbonyl을 활성화할 수 있는 반면 과량 산은 hydrazine을 양성자화해 친핵성을 낮출 수 있다. 이는 일반 화학 해석이지 MOPAC의 기작 예측이 아니다. 관련 기존 계산 수치와 파일 해시는 mopac_review/existing_reactant_mopac_values.json에 보존했다.\n\n## 반응 중심 3D 접근성\n\n기존 3D SDF에서 인덱스를 확인하고 ETKDGv3 seed 20261216으로 각 구조 최대 40 conformer를 생성, MMFF 최소화 후 최소 에너지 +5 kcal/mol 안의 최대 12개를 분석했다. Carbonyl 공격 방향은 C=O에 107°를 이루는 두 Bürgi–Dunitz 면내 방향, alpha-C/N은 결합 벡터합 반대 방향의 기하 프록시로 두었다. 1.5–4.0 Å 접근 지점마다 반응 원자 및 직접 결합 원자를 제외한 최근접 비결합 중원자 거리와 2 Å 이내 중원자 수를 계산했다.\n\nDiketone의 2.5 Å 접근 지점에서 aryl carbonyl C(index 5)의 양 방향 clearance 중앙값은 1.781 Å 및 3.297 Å, CF3-side carbonyl C(index 8)는 각 방향 2.666 Å였다. 방향과 conformer에 따른 차이가 있으므로 구조적 비교 근거로만 제시한다. 분자 간 encounter complex, 전자 효과, 용매, tautomer 및 전이상태를 모델링하지 않아 위치선택성·속도·수율 결론이 아니다. Discovery Studio는 이 계산을 수행하지 않았다. 원자 인덱스 그림, 대표 RDKit 3D 접근 벡터 도식, 실행 코드와 요약/원본 CSV는 accessibility와 figures에 저장했다.\n\n![RDKit 기반 반응 중심 접근 벡터 도식](figures/reaction_center_approach_vectors_3d.png)\n\n## 하네스 비교 및 수율\n\n공통 입력 과제와 평가 기준을 harnesses에 준비했으나 OpenCode/Pi/Feynman의 동일 provider와 모델 권한, 비용 및 한도를 검증하지 못해 모델 호출을 하지 않았다. 하네스 자체 비교 결과는 미확보 상태다. Yield-BERT의 대응 scaler/split 부재와 DRFP 실험 모델의 제한된 데이터 적용성은 그대로이며 S01/S02 채택 AI 수율은 null이다. 문헌 수율은 별도로 표시한다.\n\n## 실험 상태\n\n- EPI MPBPWIN: 부분 완료 (4개 중 1개 구조 결과).\n- MOPAC 해석: 기존 자료를 사용한 문헌·매뉴얼 검토 완료; 추가 pKa 계산 없음.\n- RDKit 접근성: 정량 descriptors와 그림/CSV 생성 완료; 단순 기하 지표의 한계 명시.\n- 하네스 비교: 실행 준비만 완료; 비용/권한 불확실로 미실행.\n- 최종 보고서와 Solar Pro 4 호출: 미실행.\n"
    },
    {
      "path": "analysis/experiment07/accessibility/approach_accessibility_by_conformer.csv",
      "sha256": "f773b55e849af478f2550d1e44546961c754d0bc7a4cf94004a7b569ff1a8153",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "molecule,reaction_step,reactive_site,atom_index,atom_element,conformer_id,relative_mmff_energy_kcal_mol,approach_model,approach_angle_deg,path_distance_from_reactive_atom_A,nearest_excluded_nonbonded_heavy_atom_A,heavy_atoms_within_2A_of_path_point,count_radius_A,excluded_atoms\n4-methylacetophenone,S01,alpha_C,0,C,0,0.0,alpha_C_outward,,1.5,3.79,0,2.0,target and directly bonded atoms\n4-methylacetophenone,S01,alpha_C,0,C,0,0.0,alpha_C_outward,,2.0,4.272,0,2.0,target and directly bonded atoms\n4-methylacetophenone,S01,alpha_C,0,C,0,0.0,alpha_C_outward,,2.5,4.758,0,2.0,target and directly bonded atoms\n4-methylacetophenone,S01,alpha_C,0,C,0,0.0,alpha_C_outward,,3.0,5.214,0,2.0,target and directly bonded atoms\n4-methylacetophenone,S01,alpha_C,0,C,0,0.0,alpha_C_outward,,4.0,6.107,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,0,0.0,BD107_side-1,107,1.5,2.53,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,0,0.0,BD107_side-1,107,2.0,2.759,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,0,0.0,BD107_side-1,107,2.5,3.052,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,0,0.0,BD107_side-1,107,3.0,3.395,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,0,0.0,BD107_side-1,107,4.0,4.176,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,0,0.0,BD107_side1,107,1.5,2.53,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,0,0.0,BD107_side1,107,2.0,2.759,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,0,0.0,BD107_side1,107,2.5,3.053,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,0,0.0,BD107_side1,107,3.0,3.395,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,0,0.0,BD107_side1,107,4.0,4.176,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,2,0.4512,BD107_side-1,107,1.5,2.574,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,2,0.4512,BD107_side-1,107,2.0,2.811,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,2,0.4512,BD107_side-1,107,2.5,3.111,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,2,0.4512,BD107_side-1,107,3.0,3.458,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,2,0.4512,BD107_side-1,107,4.0,4.245,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,2,0.4512,BD107_side1,107,1.5,2.488,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,2,0.4512,BD107_side1,107,2.0,2.707,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,2,0.4512,BD107_side1,107,2.5,2.994,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,2,0.4512,BD107_side1,107,3.0,3.213,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,2,0.4512,BD107_side1,107,4.0,3.802,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,1,0.4512,BD107_side-1,107,1.5,2.488,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,1,0.4512,BD107_side-1,107,2.0,2.707,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,1,0.4512,BD107_side-1,107,2.5,2.995,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,1,0.4512,BD107_side-1,107,3.0,3.212,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,1,0.4512,BD107_side-1,107,4.0,3.802,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,1,0.4512,BD107_side1,107,1.5,2.573,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,1,0.4512,BD107_side1,107,2.0,2.81,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,1,0.4512,BD107_side1,107,2.5,3.111,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,1,0.4512,BD107_side1,107,3.0,3.458,0,2.0,target and directly bonded atoms\nethyl_trifluoroacetate,S01,carbonyl_C,3,C,1,0.4512,BD107_side1,107,4.0,4.244,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,1,0.0,BD107_side-1,107,1.5,2.931,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,1,0.0,BD107_side-1,107,2.0,3.22,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,1,0.0,BD107_side-1,107,2.5,3.554,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,1,0.0,BD107_side-1,107,3.0,3.923,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,1,0.0,BD107_side-1,107,4.0,4.63,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,1,0.0,BD107_side1,107,1.5,1.957,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,1,0.0,BD107_side1,107,2.0,1.796,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,1,0.0,BD107_side1,107,2.5,1.767,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,1,0.0,BD107_side1,107,3.0,1.875,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,1,0.0,BD107_side1,107,4.0,2.41,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,0,0.00571,BD107_side-1,107,1.5,2.928,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,0,0.00571,BD107_side-1,107,2.0,3.213,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,0,0.00571,BD107_side-1,107,2.5,3.546,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,0,0.00571,BD107_side-1,107,3.0,3.914,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,0,0.00571,BD107_side-1,107,4.0,4.615,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,0,0.00571,BD107_side1,107,1.5,1.967,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,0,0.00571,BD107_side1,107,2.0,1.808,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,0,0.00571,BD107_side1,107,2.5,1.781,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,0,0.00571,BD107_side1,107,3.0,1.891,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,0,0.00571,BD107_side1,107,4.0,2.425,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,5,0.00571,BD107_side-1,107,1.5,1.967,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,5,0.00571,BD107_side-1,107,2.0,1.808,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,5,0.00571,BD107_side-1,107,2.5,1.781,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,5,0.00571,BD107_side-1,107,3.0,1.891,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,5,0.00571,BD107_side-1,107,4.0,2.425,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,5,0.00571,BD107_side1,107,1.5,2.928,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,5,0.00571,BD107_side1,107,2.0,3.213,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,5,0.00571,BD107_side1,107,2.5,3.546,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,5,0.00571,BD107_side1,107,3.0,3.914,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,5,0.00571,BD107_side1,107,4.0,4.615,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,6,0.00571,BD107_side-1,107,1.5,1.967,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,6,0.00571,BD107_side-1,107,2.0,1.808,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,6,0.00571,BD107_side-1,107,2.5,1.781,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,6,0.00571,BD107_side-1,107,3.0,1.891,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,6,0.00571,BD107_side-1,107,4.0,2.425,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,6,0.00571,BD107_side1,107,1.5,2.928,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,6,0.00571,BD107_side1,107,2.0,3.213,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,6,0.00571,BD107_side1,107,2.5,3.546,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,6,0.00571,BD107_side1,107,3.0,3.914,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,6,0.00571,BD107_side1,107,4.0,4.615,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,2,0.00571,BD107_side-1,107,1.5,1.967,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,2,0.00571,BD107_side-1,107,2.0,1.808,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,2,0.00571,BD107_side-1,107,2.5,1.781,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,2,0.00571,BD107_side-1,107,3.0,1.891,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,2,0.00571,BD107_side-1,107,4.0,2.425,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,2,0.00571,BD107_side1,107,1.5,2.928,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,2,0.00571,BD107_side1,107,2.0,3.213,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,2,0.00571,BD107_side1,107,2.5,3.546,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,2,0.00571,BD107_side1,107,3.0,3.914,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,2,0.00571,BD107_side1,107,4.0,4.615,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,8,1.59689,BD107_side-1,107,1.5,2.736,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,8,1.59689,BD107_side-1,107,2.0,2.988,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,8,1.59689,BD107_side-1,107,2.5,3.297,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,8,1.59689,BD107_side-1,107,3.0,3.649,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,8,1.59689,BD107_side-1,107,4.0,4.438,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,8,1.59689,BD107_side1,107,1.5,1.83,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,8,1.59689,BD107_side1,107,2.0,1.484,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,8,1.59689,BD107_side1,107,2.5,1.247,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,8,1.59689,BD107_side1,107,3.0,1.186,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,8,1.59689,BD107_side1,107,4.0,1.616,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,3,1.59689,BD107_side-1,107,1.5,1.83,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,3,1.59689,BD107_side-1,107,2.0,1.484,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,3,1.59689,BD107_side-1,107,2.5,1.247,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,3,1.59689,BD107_side-1,107,3.0,1.186,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,3,1.59689,BD107_side-1,107,4.0,1.616,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,3,1.59689,BD107_side1,107,1.5,2.736,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,3,1.59689,BD107_side1,107,2.0,2.988,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,3,1.59689,BD107_side1,107,2.5,3.297,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,3,1.59689,BD107_side1,107,3.0,3.649,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,3,1.59689,BD107_side1,107,4.0,4.438,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,4,1.59689,BD107_side-1,107,1.5,2.736,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,4,1.59689,BD107_side-1,107,2.0,2.988,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,4,1.59689,BD107_side-1,107,2.5,3.297,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,4,1.59689,BD107_side-1,107,3.0,3.649,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,4,1.59689,BD107_side-1,107,4.0,4.438,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,4,1.59689,BD107_side1,107,1.5,1.83,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,4,1.59689,BD107_side1,107,2.0,1.484,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,4,1.59689,BD107_side1,107,2.5,1.247,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,4,1.59689,BD107_side1,107,3.0,1.186,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,4,1.59689,BD107_side1,107,4.0,1.616,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,7,1.59689,BD107_side-1,107,1.5,1.83,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,7,1.59689,BD107_side-1,107,2.0,1.484,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,7,1.59689,BD107_side-1,107,2.5,1.247,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,7,1.59689,BD107_side-1,107,3.0,1.186,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,7,1.59689,BD107_side-1,107,4.0,1.617,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,7,1.59689,BD107_side1,107,1.5,2.736,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,7,1.59689,BD107_side1,107,2.0,2.988,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,7,1.59689,BD107_side1,107,2.5,3.297,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,7,1.59689,BD107_side1,107,3.0,3.649,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,7,1.59689,BD107_side1,107,4.0,4.438,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,9,1.62688,BD107_side-1,107,1.5,1.81,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,9,1.62688,BD107_side-1,107,2.0,1.457,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,9,1.62688,BD107_side-1,107,2.5,1.213,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,9,1.62688,BD107_side-1,107,3.0,1.148,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,9,1.62688,BD107_side-1,107,4.0,1.585,1,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,9,1.62688,BD107_side1,107,1.5,2.74,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,9,1.62688,BD107_side1,107,2.0,2.993,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,9,1.62688,BD107_side1,107,2.5,3.303,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,9,1.62688,BD107_side1,107,3.0,3.655,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_1,5,C,9,1.62688,BD107_side1,107,4.0,4.446,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,1,0.0,BD107_side-1,107,1.5,2.299,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,1,0.0,BD107_side-1,107,2.0,2.479,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,1,0.0,BD107_side-1,107,2.5,2.74,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,1,0.0,BD107_side-1,107,3.0,3.061,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,1,0.0,BD107_side-1,107,4.0,3.82,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,1,0.0,BD107_side1,107,1.5,2.355,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,1,0.0,BD107_side1,107,2.0,2.422,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,1,0.0,BD107_side1,107,2.5,2.587,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,1,0.0,BD107_side1,107,3.0,2.831,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,1,0.0,BD107_side1,107,4.0,3.487,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,0,0.00571,BD107_side-1,107,1.5,2.299,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,0,0.00571,BD107_side-1,107,2.0,2.48,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,0,0.00571,BD107_side-1,107,2.5,2.741,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,0,0.00571,BD107_side-1,107,3.0,3.062,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,0,0.00571,BD107_side-1,107,4.0,3.821,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,0,0.00571,BD107_side1,107,1.5,2.354,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,0,0.00571,BD107_side1,107,2.0,2.422,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,0,0.00571,BD107_side1,107,2.5,2.587,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,0,0.00571,BD107_side1,107,3.0,2.831,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,0,0.00571,BD107_side1,107,4.0,3.488,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,5,0.00571,BD107_side-1,107,1.5,2.354,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,5,0.00571,BD107_side-1,107,2.0,2.422,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,5,0.00571,BD107_side-1,107,2.5,2.587,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,5,0.00571,BD107_side-1,107,3.0,2.831,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,5,0.00571,BD107_side-1,107,4.0,3.488,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,5,0.00571,BD107_side1,107,1.5,2.299,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,5,0.00571,BD107_side1,107,2.0,2.48,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,5,0.00571,BD107_side1,107,2.5,2.741,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,5,0.00571,BD107_side1,107,3.0,3.062,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,5,0.00571,BD107_side1,107,4.0,3.821,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,6,0.00571,BD107_side-1,107,1.5,2.354,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,6,0.00571,BD107_side-1,107,2.0,2.422,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,6,0.00571,BD107_side-1,107,2.5,2.587,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,6,0.00571,BD107_side-1,107,3.0,2.831,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,6,0.00571,BD107_side-1,107,4.0,3.488,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,6,0.00571,BD107_side1,107,1.5,2.299,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,6,0.00571,BD107_side1,107,2.0,2.48,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,6,0.00571,BD107_side1,107,2.5,2.741,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,6,0.00571,BD107_side1,107,3.0,3.062,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,6,0.00571,BD107_side1,107,4.0,3.821,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,2,0.00571,BD107_side-1,107,1.5,2.354,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,2,0.00571,BD107_side-1,107,2.0,2.422,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,2,0.00571,BD107_side-1,107,2.5,2.587,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,2,0.00571,BD107_side-1,107,3.0,2.831,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,2,0.00571,BD107_side-1,107,4.0,3.488,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,2,0.00571,BD107_side1,107,1.5,2.299,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,2,0.00571,BD107_side1,107,2.0,2.48,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,2,0.00571,BD107_side1,107,2.5,2.741,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,2,0.00571,BD107_side1,107,3.0,3.062,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,2,0.00571,BD107_side1,107,4.0,3.821,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,8,1.59689,BD107_side-1,107,1.5,2.29,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,8,1.59689,BD107_side-1,107,2.0,2.466,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,8,1.59689,BD107_side-1,107,2.5,2.591,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,8,1.59689,BD107_side-1,107,3.0,2.647,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,8,1.59689,BD107_side-1,107,4.0,3.015,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,8,1.59689,BD107_side1,107,1.5,2.635,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,8,1.59689,BD107_side1,107,2.0,2.888,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,8,1.59689,BD107_side1,107,2.5,3.199,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,8,1.59689,BD107_side1,107,3.0,3.554,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,8,1.59689,BD107_side1,107,4.0,4.351,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,3,1.59689,BD107_side-1,107,1.5,2.635,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,3,1.59689,BD107_side-1,107,2.0,2.888,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,3,1.59689,BD107_side-1,107,2.5,3.199,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,3,1.59689,BD107_side-1,107,3.0,3.554,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,3,1.59689,BD107_side-1,107,4.0,4.351,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,3,1.59689,BD107_side1,107,1.5,2.29,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,3,1.59689,BD107_side1,107,2.0,2.466,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,3,1.59689,BD107_side1,107,2.5,2.591,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,3,1.59689,BD107_side1,107,3.0,2.647,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,3,1.59689,BD107_side1,107,4.0,3.015,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,4,1.59689,BD107_side-1,107,1.5,2.29,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,4,1.59689,BD107_side-1,107,2.0,2.466,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,4,1.59689,BD107_side-1,107,2.5,2.591,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,4,1.59689,BD107_side-1,107,3.0,2.647,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,4,1.59689,BD107_side-1,107,4.0,3.015,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,4,1.59689,BD107_side1,107,1.5,2.635,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,4,1.59689,BD107_side1,107,2.0,2.888,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,4,1.59689,BD107_side1,107,2.5,3.199,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,4,1.59689,BD107_side1,107,3.0,3.554,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,4,1.59689,BD107_side1,107,4.0,4.351,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,7,1.59689,BD107_side-1,107,1.5,2.635,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,7,1.59689,BD107_side-1,107,2.0,2.888,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,7,1.59689,BD107_side-1,107,2.5,3.199,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,7,1.59689,BD107_side-1,107,3.0,3.554,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,7,1.59689,BD107_side-1,107,4.0,4.351,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,7,1.59689,BD107_side1,107,1.5,2.29,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,7,1.59689,BD107_side1,107,2.0,2.466,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,7,1.59689,BD107_side1,107,2.5,2.591,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,7,1.59689,BD107_side1,107,3.0,2.647,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,7,1.59689,BD107_side1,107,4.0,3.015,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,9,1.62688,BD107_side-1,107,1.5,2.638,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,9,1.62688,BD107_side-1,107,2.0,2.892,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,9,1.62688,BD107_side-1,107,2.5,3.204,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,9,1.62688,BD107_side-1,107,3.0,3.56,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,9,1.62688,BD107_side-1,107,4.0,4.356,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,9,1.62688,BD107_side1,107,1.5,2.293,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,9,1.62688,BD107_side1,107,2.0,2.471,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,9,1.62688,BD107_side1,107,2.5,2.567,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,9,1.62688,BD107_side1,107,3.0,2.62,0,2.0,target and directly bonded atoms\ndiketone,S02,carbonyl_C_2,8,C,9,1.62688,BD107_side1,107,4.0,2.987,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,0,0.0,N_outward,,1.5,3.803,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,0,0.0,N_outward,,2.0,4.266,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,0,0.0,N_outward,,2.5,4.682,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,0,0.0,N_outward,,3.0,5.112,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,0,0.0,N_outward,,4.0,6.006,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,2,3.18784,N_outward,,1.5,3.814,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,2,3.18784,N_outward,,2.0,4.291,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,2,3.18784,N_outward,,2.5,4.741,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,2,3.18784,N_outward,,3.0,5.174,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,2,3.18784,N_outward,,4.0,6.071,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,1,3.20095,N_outward,,1.5,3.815,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,1,3.20095,N_outward,,2.0,4.291,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,1,3.20095,N_outward,,2.5,4.742,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,1,3.20095,N_outward,,3.0,5.175,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_1,0,N,1,3.20095,N_outward,,4.0,6.072,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,0,0.0,N_outward,,1.5,2.854,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,0,0.0,N_outward,,2.0,3.146,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,0,0.0,N_outward,,2.5,3.486,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,0,0.0,N_outward,,3.0,3.861,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,0,0.0,N_outward,,4.0,4.681,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,2,3.18784,N_outward,,1.5,2.855,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,2,3.18784,N_outward,,2.0,3.147,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,2,3.18784,N_outward,,2.5,3.487,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,2,3.18784,N_outward,,3.0,3.863,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,2,3.18784,N_outward,,4.0,4.683,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,1,3.20095,N_outward,,1.5,2.855,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,1,3.20095,N_outward,,2.0,3.148,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,1,3.20095,N_outward,,2.5,3.488,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,1,3.20095,N_outward,,3.0,3.863,0,2.0,target and directly bonded atoms\n4-sulfamidophenylhydrazine,S02,hydrazine_N_2,1,N,1,3.20095,N_outward,,4.0,4.684,0,2.0,target and directly bonded atoms\n"
    },
    {
      "path": "analysis/experiment07/accessibility/approach_accessibility_summary.csv",
      "sha256": "fb79cc08068fb1ab8034cb6e798f63679ffa942cd813791ad95d69cb37e88065",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "molecule,reactive_site,approach_model,path_distance_A,n_conformer_directions,median_nearest_heavy_atom_A,min_nearest_heavy_atom_A,median_heavy_atom_count_within_2A,interpretation\n4-methylacetophenone,alpha_C,alpha_C_outward,1.5,1,3.79,3.79,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-methylacetophenone,alpha_C,alpha_C_outward,2.0,1,4.272,4.272,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-methylacetophenone,alpha_C,alpha_C_outward,2.5,1,4.758,4.758,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-methylacetophenone,alpha_C,alpha_C_outward,3.0,1,5.214,5.214,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-methylacetophenone,alpha_C,alpha_C_outward,4.0,1,6.107,6.107,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-sulfamidophenylhydrazine,hydrazine_N_1,N_outward,1.5,3,3.814,3.803,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-sulfamidophenylhydrazine,hydrazine_N_1,N_outward,2.0,3,4.291,4.266,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-sulfamidophenylhydrazine,hydrazine_N_1,N_outward,2.5,3,4.741,4.682,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-sulfamidophenylhydrazine,hydrazine_N_1,N_outward,3.0,3,5.174,5.112,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-sulfamidophenylhydrazine,hydrazine_N_1,N_outward,4.0,3,6.071,6.006,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-sulfamidophenylhydrazine,hydrazine_N_2,N_outward,1.5,3,2.855,2.854,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-sulfamidophenylhydrazine,hydrazine_N_2,N_outward,2.0,3,3.147,3.146,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-sulfamidophenylhydrazine,hydrazine_N_2,N_outward,2.5,3,3.487,3.486,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-sulfamidophenylhydrazine,hydrazine_N_2,N_outward,3.0,3,3.863,3.861,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n4-sulfamidophenylhydrazine,hydrazine_N_2,N_outward,4.0,3,4.683,4.681,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_1,BD107_side-1,1.5,10,1.967,1.81,1.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_1,BD107_side-1,2.0,10,1.808,1.457,1.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_1,BD107_side-1,2.5,10,1.781,1.213,1.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_1,BD107_side-1,3.0,10,1.891,1.148,1.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_1,BD107_side-1,4.0,10,2.425,1.585,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_1,BD107_side1,1.5,10,2.736,1.83,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_1,BD107_side1,2.0,10,2.988,1.484,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_1,BD107_side1,2.5,10,3.297,1.247,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_1,BD107_side1,3.0,10,3.649,1.186,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_1,BD107_side1,4.0,10,4.438,1.616,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_2,BD107_side-1,1.5,10,2.354,2.29,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_2,BD107_side-1,2.0,10,2.473,2.422,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_2,BD107_side-1,2.5,10,2.666,2.587,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_2,BD107_side-1,3.0,10,2.946,2.647,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_2,BD107_side-1,4.0,10,3.654,3.015,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_2,BD107_side1,1.5,10,2.299,2.29,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_2,BD107_side1,2.0,10,2.476,2.422,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_2,BD107_side1,2.5,10,2.666,2.567,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_2,BD107_side1,3.0,10,2.946,2.62,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\ndiketone,carbonyl_C_2,BD107_side1,4.0,10,3.655,2.987,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\nethyl_trifluoroacetate,carbonyl_C,BD107_side-1,1.5,3,2.53,2.488,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\nethyl_trifluoroacetate,carbonyl_C,BD107_side-1,2.0,3,2.759,2.707,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\nethyl_trifluoroacetate,carbonyl_C,BD107_side-1,2.5,3,3.052,2.995,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\nethyl_trifluoroacetate,carbonyl_C,BD107_side-1,3.0,3,3.395,3.212,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\nethyl_trifluoroacetate,carbonyl_C,BD107_side-1,4.0,3,4.176,3.802,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\nethyl_trifluoroacetate,carbonyl_C,BD107_side1,1.5,3,2.53,2.488,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\nethyl_trifluoroacetate,carbonyl_C,BD107_side1,2.0,3,2.759,2.707,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\nethyl_trifluoroacetate,carbonyl_C,BD107_side1,2.5,3,3.053,2.994,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\nethyl_trifluoroacetate,carbonyl_C,BD107_side1,3.0,3,3.395,3.213,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\nethyl_trifluoroacetate,carbonyl_C,BD107_side1,4.0,3,4.176,3.802,0.0,intramolecular geometric shielding descriptor; not rate or selectivity\n"
    },
    {
      "path": "analysis/experiment07/accessibility/atom_mapping_and_method.json",
      "sha256": "6bdffdbb7e69e2f2e606dccab4ddc8d40d6f6566766c912c1863611f58969773",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"source_sdf\": \"school_handoff\\\\structures\\\\celecoxib_route_structures_3d.sdf\",\n  \"source_sdf_sha256\": \"2ca1432a07ec18660c9328efc5a743b8e20e07beb84ae952a007a4dc0fa2de0d\",\n  \"rdkit_version\": \"2026.09.3\",\n  \"ETKDG\": \"ETKDGv3\",\n  \"seed\": 20261216,\n  \"requested_conformers\": 40,\n  \"selected_rule\": \"up to 12 lowest-energy MMFF conformers within 5 kcal/mol of minimum after minimization\",\n  \"MMFF\": \"MMFF94s? RDKit MMFF force field default MMFF94\",\n  \"approach\": \"carbonyl: two Bürgi–Dunitz-plane vectors at 107 degrees to C=O; alpha-C/hydrazine N: approximate outward direction from bonded-atom vectors\",\n  \"distance_grid_A\": [\n    1.5,\n    2.0,\n    2.5,\n    3.0,\n    4.0\n  ],\n  \"heavy_atom_count_radius_A\": 2.0,\n  \"excluded\": \"reactive atom and its directly bonded atoms; intramolecular heavy atoms only\",\n  \"molecule_atom_maps\": [\n    {\n      \"name\": \"4-methylacetophenone\",\n      \"sdf_record\": 2,\n      \"atom_count_heavy\": 10,\n      \"canonical_smiles\": \"CC(=O)c1ccc(C)cc1\",\n      \"formula\": \"C9H10O\",\n      \"target_atoms\": [\n        {\n          \"index\": 0,\n          \"element\": \"C\",\n          \"neighbors\": [\n            {\n              \"index\": 1,\n              \"element\": \"C\",\n              \"bond\": \"SINGLE\"\n            }\n          ]\n        }\n      ],\n      \"candidate_conformers\": 1,\n      \"selected_conformers\": 1,\n      \"relative_energy_window_kcal_mol\": 5.0,\n      \"selected_energy_range_kcal_mol\": [\n        0.0,\n        0.0\n      ]\n    },\n    {\n      \"name\": \"ethyl_trifluoroacetate\",\n      \"sdf_record\": 3,\n      \"atom_count_heavy\": 9,\n      \"canonical_smiles\": \"CCOC(=O)C(F)(F)F\",\n      \"formula\": \"C4H5F3O2\",\n      \"target_atoms\": [\n        {\n          \"index\": 3,\n          \"element\": \"C\",\n          \"neighbors\": [\n            {\n              \"index\": 2,\n              \"element\": \"O\",\n              \"bond\": \"SINGLE\"\n            },\n            {\n              \"index\": 4,\n              \"element\": \"O\",\n              \"bond\": \"DOUBLE\"\n            },\n            {\n              \"index\": 5,\n              \"element\": \"C\",\n              \"bond\": \"SINGLE\"\n            }\n          ]\n        }\n      ],\n      \"candidate_conformers\": 3,\n      \"selected_conformers\": 3,\n      \"relative_energy_window_kcal_mol\": 5.0,\n      \"selected_energy_range_kcal_mol\": [\n        0.0,\n        0.45120118224373584\n      ]\n    },\n    {\n      \"name\": \"diketone\",\n      \"sdf_record\": 4,\n      \"atom_count_heavy\": 16,\n      \"canonical_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n      \"formula\": \"C11H9F3O2\",\n      \"target_atoms\": [\n        {\n          \"index\": 5,\n          \"element\": \"C\",\n          \"neighbors\": [\n            {\n              \"index\": 4,\n              \"element\": \"C\",\n              \"bond\": \"SINGLE\"\n            },\n            {\n              \"index\": 6,\n              \"element\": \"O\",\n              \"bond\": \"DOUBLE\"\n            },\n            {\n              \"index\": 7,\n              \"element\": \"C\",\n              \"bond\": \"SINGLE\"\n            }\n          ]\n        },\n        {\n          \"index\": 8,\n          \"element\": \"C\",\n          \"neighbors\": [\n            {\n              \"index\": 7,\n              \"element\": \"C\",\n              \"bond\": \"SINGLE\"\n            },\n            {\n              \"index\": 9,\n              \"element\": \"O\",\n              \"bond\": \"DOUBLE\"\n            },\n            {\n              \"index\": 10,\n              \"element\": \"C\",\n              \"bond\": \"SINGLE\"\n            }\n          ]\n        }\n      ],\n      \"candidate_conformers\": 10,\n      \"selected_conformers\": 10,\n      \"relative_energy_window_kcal_mol\": 5.0,\n      \"selected_energy_range_kcal_mol\": [\n        0.0,\n        1.6268769292269099\n      ]\n    },\n    {\n      \"name\": \"4-sulfamidophenylhydrazine\",\n      \"sdf_record\": 5,\n      \"atom_count_heavy\": 12,\n      \"canonical_smiles\": \"NNc1ccc(S(N)(=O)=O)cc1\",\n      \"formula\": \"C6H9N3O2S\",\n      \"target_atoms\": [\n        {\n          \"index\": 0,\n          \"element\": \"N\",\n          \"neighbors\": [\n            {\n              \"index\": 1,\n              \"element\": \"N\",\n              \"bond\": \"SINGLE\"\n            }\n          ]\n        },\n        {\n          \"index\": 1,\n          \"element\": \"N\",\n          \"neighbors\": [\n            {\n              \"index\": 0,\n              \"element\": \"N\",\n              \"bond\": \"SINGLE\"\n            },\n            {\n              \"index\": 2,\n              \"element\": \"C\",\n              \"bond\": \"SINGLE\"\n            }\n          ]\n        }\n      ],\n      \"candidate_conformers\": 3,\n      \"selected_conformers\": 3,\n      \"relative_energy_window_kcal_mol\": 5.0,\n      \"selected_energy_range_kcal_mol\": [\n        0.0,\n        3.2009452690053415\n      ]\n    }\n  ],\n  \"limitations\": [\n    \"isolated molecules rather than encounter complexes\",\n    \"not solvent-aware or reaction trajectory analysis\",\n    \"N lone pair orientation approximated geometrically\",\n    \"no prediction of kinetics, yield, or regioselectivity\"\n  ]\n}\n"
    },
    {
      "path": "analysis/experiment07/accessibility/execution_result.json",
      "sha256": "adc79a22b27212056292db0ed3a969e93f1974db7eba17274839e944713f20d1",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"status\": \"partial_success\",\n  \"analysis\": \"RDKit conformer-ensemble local approach shielding descriptors\",\n  \"molecules\": 4,\n  \"detail_rows\": 265,\n  \"summary_rows\": 45,\n  \"elapsed_seconds\": 3.731,\n  \"python_version\": \"3.12.10\",\n  \"rdkit_version\": \"2026.09.3\",\n  \"files\": [\n    \"runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment07\\\\accessibility\\\\approach_accessibility_by_conformer.csv\",\n    \"runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment07\\\\accessibility\\\\approach_accessibility_summary.csv\",\n    \"runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment07\\\\accessibility\\\\atom_mapping_and_method.json\",\n    \"runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment07\\\\figures\\\\reaction_center_approach_vectors_3d.png\"\n  ]\n}\n"
    },
    {
      "path": "analysis/experiment07/epi_temperature_property_comparison.csv",
      "sha256": "dcec8c906e246826e7c2eec50e5916507b0154d924d3316487d24f63429c6949",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "step_id,model_id,rank,score,temperature_original,temperature_unit_original,temperature_c,analyte,epi_predicted_mp_c,epi_predicted_bp_c,epi_database_mp_c,epi_database_bp_c,scope_note\nAIZ-R01-S01,parrot,1,-2.2676,,,,4-methylacetophenone,7.85,209.72,28,226,Parrot provides no temperature; fields left blank.\nAIZ-R01-S01,parrot,1,-2.2676,,,,ethyl trifluoroacetate,,,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S01,parrot,2,-2.5014,,,,4-methylacetophenone,7.85,209.72,28,226,Parrot provides no temperature; fields left blank.\nAIZ-R01-S01,parrot,2,-2.5014,,,,ethyl trifluoroacetate,,,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S01,parrot,3,-2.9515,,,,4-methylacetophenone,7.85,209.72,28,226,Parrot provides no temperature; fields left blank.\nAIZ-R01-S01,parrot,3,-2.9515,,,,ethyl trifluoroacetate,,,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S02,parrot,1,-1.2558,,,,beta-diketone,,,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S02,parrot,1,-1.2558,,,,hydrazine,,,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S02,parrot,1,-1.2558,,,,Celecoxib,212.62,500.04,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S02,parrot,2,-2.1196,,,,beta-diketone,,,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S02,parrot,2,-2.1196,,,,hydrazine,,,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S02,parrot,2,-2.1196,,,,Celecoxib,212.62,500.04,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S02,parrot,3,-2.5905,,,,beta-diketone,,,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S02,parrot,3,-2.5905,,,,hydrazine,,,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S02,parrot,3,-2.5905,,,,Celecoxib,212.62,500.04,,,Parrot provides no temperature; fields left blank.\nAIZ-R01-S01,askcos_context_recommender,1,0.03480020978320285,270.73196086585517,K,-2.4180391341448058,4-methylacetophenone,7.85,209.72,28,226,Pure-component reference only; solvent/concentration matter.\nAIZ-R01-S01,askcos_context_recommender,1,0.03480020978320285,270.73196086585517,K,-2.4180391341448058,ethyl trifluoroacetate,,,,,EPI property not run for this analyte.\nAIZ-R01-S01,askcos_context_recommender,2,0.030121426603923297,269.9738682568073,K,-3.176131743192684,4-methylacetophenone,7.85,209.72,28,226,Pure-component reference only; solvent/concentration matter.\nAIZ-R01-S01,askcos_context_recommender,2,0.030121426603923297,269.9738682568073,K,-3.176131743192684,ethyl trifluoroacetate,,,,,EPI property not run for this analyte.\nAIZ-R01-S01,askcos_context_recommender,3,0.014232483170678153,268.1166935920715,K,-5.033306407928478,4-methylacetophenone,7.85,209.72,28,226,Pure-component reference only; solvent/concentration matter.\nAIZ-R01-S01,askcos_context_recommender,3,0.014232483170678153,268.1166935920715,K,-5.033306407928478,ethyl trifluoroacetate,,,,,EPI property not run for this analyte.\nAIZ-R01-S02,askcos_context_recommender,1,0.28865941850984633,301.81007832884785,K,28.660078328847874,beta-diketone,,,,,EPI property not run for this analyte.\nAIZ-R01-S02,askcos_context_recommender,1,0.28865941850984633,301.81007832884785,K,28.660078328847874,hydrazine,,,,,EPI property not run for this analyte.\nAIZ-R01-S02,askcos_context_recommender,1,0.28865941850984633,301.81007832884785,K,28.660078328847874,Celecoxib,212.62,500.04,,,\"Celecoxib is the S02 product, not a reaction substrate.\"\nAIZ-R01-S02,askcos_context_recommender,2,0.03330038195842342,299.1054120361805,K,25.95541203618052,beta-diketone,,,,,EPI property not run for this analyte.\nAIZ-R01-S02,askcos_context_recommender,2,0.03330038195842342,299.1054120361805,K,25.95541203618052,hydrazine,,,,,EPI property not run for this analyte.\nAIZ-R01-S02,askcos_context_recommender,2,0.03330038195842342,299.1054120361805,K,25.95541203618052,Celecoxib,212.62,500.04,,,\"Celecoxib is the S02 product, not a reaction substrate.\"\nAIZ-R01-S02,askcos_context_recommender,3,0.03227580546155031,298.6392867565155,K,25.489286756515526,beta-diketone,,,,,EPI property not run for this analyte.\nAIZ-R01-S02,askcos_context_recommender,3,0.03227580546155031,298.6392867565155,K,25.489286756515526,hydrazine,,,,,EPI property not run for this analyte.\nAIZ-R01-S02,askcos_context_recommender,3,0.03227580546155031,298.6392867565155,K,25.489286756515526,Celecoxib,212.62,500.04,,,\"Celecoxib is the S02 product, not a reaction substrate.\"\n"
    },
    {
      "path": "analysis/experiment07/experiment07_manifest.json",
      "sha256": "aab8384ffe4f9f40b080cb1b18825ef0596c30606b3fa4cbebf1a1a1f107ecff",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"experiment07-manifest-v1\",\n  \"experiment_id\": \"experiment07\",\n  \"parent_run_id\": \"celecoxib-20261214-experiment01-askcos-local\",\n  \"created_utc\": \"2026-12-15T16:06:42.102518+00:00\",\n  \"status\": \"partial_success\",\n  \"evidence\": [\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/approach_accessibility_by_conformer.csv\",\n      \"bytes\": 29083,\n      \"sha256\": \"b419b1cc86929db5668af7d4fa6f2787764ce00f9ac3b4443b6eaab74f71dbf2\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/approach_accessibility_summary.csv\",\n      \"bytes\": 6314,\n      \"sha256\": \"536fa3ca3cfcbe367a99025cb2bf01bef3258e7323056da1a102c519cd54d0e7\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/atom_mapping_and_method.json\",\n      \"bytes\": 5081,\n      \"sha256\": \"2ea08fea5db14771fcdf5f43250cfb6081b2165b4714ef96c27c82c1859bce81\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/execution_result.json\",\n      \"bytes\": 829,\n      \"sha256\": \"b8816cc7ec1a8b2237eb496dc95420dd1af542fdf4df0b52b3e2ce9fc3dd6769\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/epi_temperature_property_comparison.csv\",\n      \"bytes\": 4427,\n      \"sha256\": \"113a7e02b1c2364d84eca10f5567f1450f9265af19516031275bb82050bf5c59\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/EXPERIMENT07_REPORT.md\",\n      \"bytes\": 6383,\n      \"sha256\": \"18061c3c72fc19457a45f38b159a33f406944df4c89047d1b74deaa4bc425fac\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/experiment07_results.json\",\n      \"bytes\": 4076,\n      \"sha256\": \"3daa11e9d4e97354100807b838a1eacff6231f6cd84940df1ea9a501ed46ce99\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/figures/4-methylacetophenone_atom_indices.png\",\n      \"bytes\": 33687,\n      \"sha256\": \"9e568cef6bb44e87253eec63266d1e21035c9754514669b437b582cf80e3d838\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/figures/4-sulfamidophenylhydrazine_atom_indices.png\",\n      \"bytes\": 44296,\n      \"sha256\": \"f28dd401b42b9675ec707cc02e70bd36d66bffc8f3fba27135495d4f271f4054\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/figures/approach_accessibility_summary.png\",\n      \"bytes\": 113398,\n      \"sha256\": \"a6fdc8fd2ea610eee52814f5bebfe697f397b12baee08df54fc19ea851137a18\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/figures/diketone_atom_indices.png\",\n      \"bytes\": 46854,\n      \"sha256\": \"258233535642012953928b2c9c27a3b5f2264f6086b3fe4b30d93ab875bcf5bb\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/figures/epi_s01_temperature_mp_comparison.png\",\n      \"bytes\": 43466,\n      \"sha256\": \"efadba97070c7313b89041ee6f9c3d406fccbe69ec9da25527a2471a7bf92ab4\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/figures/ethyl_trifluoroacetate_atom_indices.png\",\n      \"bytes\": 36405,\n      \"sha256\": \"fb04b314f306642d7343a816f606047ae8b8b33e58ba0a357070efde2da9954b\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/figures/reaction_center_approach_vectors_3d.png\",\n      \"bytes\": 348436,\n      \"sha256\": \"3502d6d3b506cc0a777da65031d72dfba8a643390e46b02d5ac287fb5b0c9cb3\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/harnesses/common_task.md\",\n      \"bytes\": 439,\n      \"sha256\": \"c9db1efbcb587c03607bb813ba7c7d00a094aabf4b5850c5dfcd960fdd7571c0\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/harnesses/evaluation_rubric.csv\",\n      \"bytes\": 327,\n      \"sha256\": \"2a65b5e42be88059185805905a6e584f9929f71fe4aa58c432b2c2d4e63edf8d\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/model_status.csv\",\n      \"bytes\": 634,\n      \"sha256\": \"db938cf4568d6e00d46dd0b86af0b4bf5837536778b43417f17d5c6b2d011ed5\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/mopac_review/existing_reactant_mopac_values.json\",\n      \"bytes\": 4045,\n      \"sha256\": \"c618cc48a088e92e0ecd7b6cf39fd1e16cd8119876c992334d9eee078e612e8b\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/episuite_experiment07_results.json\",\n      \"bytes\": 2251,\n      \"sha256\": \"c73f1eedc7fb28b205b629d0c3793dbe5068f495f4dbb07006729d681a069671\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_output.txt\",\n      \"bytes\": 2619,\n      \"sha256\": \"38ddad9024036f897f5af269c50f331468b6014f7e3cce3d2255ffdd917271d9\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_result_screen.png\",\n      \"bytes\": 96463,\n      \"sha256\": \"b671d756c12eebe71333ae85e39d2bc70ddc29089232d18971255b1fbaa6d116\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/mpbp_4_sulfamidophenylhydrazine_output_copy_notice_not_chemistry_result.txt\",\n      \"bytes\": 163,\n      \"sha256\": \"f0de60693af0522e535a629e0cd14716310e0ca497d90ea836e944df8926d4fa\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/mpbp_4_sulfamidophenylhydrazine_result_screen_stale_methylacetophenone_view.png\",\n      \"bytes\": 367315,\n      \"sha256\": \"1a933b0e3320238f21c801a02a1426b8344d2937d82617581a63e9f1ffda6a24\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/mpbp_diketone_output_copy_notice_not_chemistry_result.txt\",\n      \"bytes\": 163,\n      \"sha256\": \"f0de60693af0522e535a629e0cd14716310e0ca497d90ea836e944df8926d4fa\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/mpbp_diketone_result_screen_stale_methylacetophenone_view.png\",\n      \"bytes\": 367315,\n      \"sha256\": \"1a933b0e3320238f21c801a02a1426b8344d2937d82617581a63e9f1ffda6a24\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/mpbp_ethyl_trifluoroacetate_output_copy_notice_not_chemistry_result.txt\",\n      \"bytes\": 163,\n      \"sha256\": \"f0de60693af0522e535a629e0cd14716310e0ca497d90ea836e944df8926d4fa\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/episuite/mpbp_ethyl_trifluoroacetate_result_screen_stale_methylacetophenone_view.png\",\n      \"bytes\": 77421,\n      \"sha256\": \"9760da96a3b5c78deb699522547681e717d34342873c88d2d8929335640b3474\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/raw/identity/substrate_identities.json\",\n      \"bytes\": 1491,\n      \"sha256\": \"a849b50ff6a20727e64075817eb3b0d557f710b1d6481716342603c75556eaa6\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/scripts/analyze_accessibility.py\",\n      \"bytes\": 15121,\n      \"sha256\": \"ebc6c6bac9656ab331c1ab34221b2d3670522be0443dd996dd475b91c9f0e6f9\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/scripts/build_experiment07.py\",\n      \"bytes\": 20687,\n      \"sha256\": \"900304a8d1d8f018bef7744f1389b29753deba16cb768dff413f768ce2623a00\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/scripts/run_mpbp_gui.ps1\",\n      \"bytes\": 3075,\n      \"sha256\": \"15f3fa37f9d5b862e7a72f4a9545ffb51e3353c11260aa9b04f5e50fad000450\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/scripts/verify_docx_smoke.py\",\n      \"bytes\": 2290,\n      \"sha256\": \"1c84c7cbd89e3b7383f1ae9ed9b2d78874be7934fc42ef09873fd82299f34aae\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/scripts/verify_experiment07_bundle.py\",\n      \"bytes\": 3428,\n      \"sha256\": \"4538cb03ea428871452f9ac646ad0fe769d02b37f58ba8898dcbdf0b369afec5\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke.docx\",\n      \"bytes\": 146390,\n      \"sha256\": \"d0bec379df5f43b0e9439c13d5073d0cc9cd0aaaf1b89b55800e94d116e91b0d\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke.md\",\n      \"bytes\": 231,\n      \"sha256\": \"c5218b396e0796e06772c301a886a481e19370171f9d5260370ecb6e27367415\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke.render.json\",\n      \"bytes\": 829,\n      \"sha256\": \"09fed55607639f939309307956f27b0c8cada0e9f320ad0976788f3a7eceeb1b\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_check.json\",\n      \"bytes\": 265,\n      \"sha256\": \"c0d36bbf7fd301f32856a69bcaa5add9e58b9381ca221a798e47d3b521fa1c48\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_check_v2.json\",\n      \"bytes\": 358,\n      \"sha256\": \"2c14e431d7600750e87b9022056ca6cb2689f45b43821b1a2f752ddc3e586086\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_experiment07.docx\",\n      \"bytes\": 417612,\n      \"sha256\": \"5efbcb7c7634b3d21f5f56426f0df01b4c2cc384bb861c543c21fd69a5bf3b61\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_experiment07.md\",\n      \"bytes\": 318,\n      \"sha256\": \"cab73b2946a0f533eb89c1dfd74205b69f967c655a622244639eb85ffbbe6e8d\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_experiment07.render.json\",\n      \"bytes\": 857,\n      \"sha256\": \"9d611759fd0f90af5edd226a8fea0fae0c3c133d4a9d358fca7ac1b8f4617fa6\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_experiment07_check.json\",\n      \"bytes\": 337,\n      \"sha256\": \"c9a25d22ad192669668e36b27b1a7606acf37b53f89f67142f02812ab07df719\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_experiment07_v2.docx\",\n      \"bytes\": 375790,\n      \"sha256\": \"115dc123d9ab69a3f5cfc5b3d95c2e30b856caf9ac04be8d13dbf1ed163f73e7\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_experiment07_v2.render.json\",\n      \"bytes\": 860,\n      \"sha256\": \"73c7509a432b6897a4e85e54e648cb264dcad94aa1a23fa158cfb66fc85a5eb2\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_experiment07_v2_check.json\",\n      \"bytes\": 609,\n      \"sha256\": \"b175cdeb978c85832189e86d2689d0c2b33d29f0360ec2374f70431d01be898f\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_v2.docx\",\n      \"bytes\": 146173,\n      \"sha256\": \"0071883198d456aa2c4f7ced8565b12ccf763c3fb1675132b8f898a175ea54dd\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/verification/docx_smoke_v2.render.json\",\n      \"bytes\": 832,\n      \"sha256\": \"4d423d3867f11ee19ed26ed76a3b731ff395ef289cf43ac11079050fd428a76c\"\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/mopac/parsed/mopac_results.json\",\n      \"bytes\": 12590,\n      \"sha256\": \"ce5b6547a20e77d666c4872492d89fabf3951a28684b15bae63230bf80b2f956\",\n      \"reused_source\": true\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/condition_candidates_comparison.csv\",\n      \"bytes\": 3844,\n      \"sha256\": \"93c5e3136c8d3f7cf18ae299992c2578ab70c003364e1fc6a284b175cf7998c3\",\n      \"reused_source\": true\n    },\n    {\n      \"path\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/experiment06_results.json\",\n      \"bytes\": 14621,\n      \"sha256\": \"33bd676e602e89e9d085d040d363e067a076c667c18b36db07cf5871b7064c18\",\n      \"reused_source\": true\n    },\n    {\n      \"path\": \"school_handoff/structures/celecoxib_route_structures_3d.sdf\",\n      \"bytes\": 12592,\n      \"sha256\": \"2ca1432a07ec18660c9328efc5a743b8e20e07beb84ae952a007a4dc0fa2de0d\",\n      \"reused_source\": true\n    }\n  ]\n}\n"
    },
    {
      "path": "analysis/experiment07/experiment07_results.json",
      "sha256": "dfa81d81f8343d38313398005ab5e377e3170cb3961770f5136839d1f77ec2b3",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"experiment07-results-v1\",\n  \"experiment_id\": \"experiment07\",\n  \"target\": \"Celecoxib\",\n  \"inchikey\": \"RZEKVGVHFLEQIL-UHFFFAOYSA-N\",\n  \"parent_run_id\": \"celecoxib-20261214-experiment01-askcos-local\",\n  \"created_utc\": \"2026-12-15T16:06:42.056292+00:00\",\n  \"status\": \"partial_success\",\n  \"episuite\": {\n    \"status\": \"INFERENCE_VERIFIED_ONE_OF_FOUR; other requested compounds blocked by GUI modal\",\n    \"suite\": \"EPI v4.10 observed; MPBPWIN v1.43\",\n    \"tested_compound\": {\n      \"name\": \"4-methylacetophenone\",\n      \"cas\": \"122-00-9\",\n      \"input_smiles\": \"CC(=O)C1=CC=C(C)C=C1\",\n      \"reported_smiles\": \"CC(=O)c1ccc(C)cc1\",\n      \"formula\": \"C9 H10 O1\",\n      \"database_reference\": {\n        \"name\": \"P-METHYLACETOPHENONE\",\n        \"cas\": \"000122-00-9\",\n        \"mp_c\": 28.0,\n        \"bp_c\": 226.0,\n        \"classification\": \"EPI experimental database structure match, not independently verified as literature measurement\"\n      },\n      \"predictions\": {\n        \"bp_c\": 209.72,\n        \"bp_method\": \"Adapted Stein and Brown Method\",\n        \"mp_joback_c\": 6.9,\n        \"mp_gold_ogle_c\": 8.79,\n        \"selected_mp_c\": 7.85,\n        \"selected_mp_method\": \"mean of Joback and Gold/Ogle estimates\"\n      },\n      \"raw\": \"analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_output.txt\",\n      \"screenshot\": \"analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_result_screen.png\"\n    },\n    \"not_run\": [\n      {\n        \"name\": \"ethyl trifluoroacetate\",\n        \"cas\": \"383-63-1\",\n        \"smiles\": \"CCOC(=O)C(F)(F)F\",\n        \"status\": \"blocked\",\n        \"reason\": \"MPBPWIN clipboard confirmation modal disabled main form; output not acquired.\"\n      },\n      {\n        \"name\": \"4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione\",\n        \"cas\": \"720-94-5\",\n        \"smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n        \"status\": \"not_run\",\n        \"reason\": \"Same GUI modal blocked independent calculation.\"\n      },\n      {\n        \"name\": \"4-sulfamidophenylhydrazine neutral free base\",\n        \"cas\": \"4392-54-5\",\n        \"smiles\": \"NNc1ccc(S(N)(=O)=O)cc1\",\n        \"status\": \"not_run\",\n        \"reason\": \"Same GUI modal blocked independent calculation.\"\n      }\n    ],\n    \"celecoxib\": \"Experiment06 KOWWIN/MPBPWIN and WSKOWWIN 4.341 mg/L at 25 C reused, not rerun.\",\n    \"source\": \"https://www.epa.gov/sites/default/files/2015-05/documents/05.pdf\",\n    \"limits\": [\n      \"screening estimate, not measurement\",\n      \"program database match values are not independently verified literature values\",\n      \"pure-component phase does not prove solubility or reaction outcome\"\n    ]\n  },\n  \"mopac_review\": \"Existing PM6/COSMO results reused; no suitable documented C-H/N-H pKa used.\",\n  \"rdkit_accessibility\": {\n    \"status\": \"partial_success\",\n    \"analysis\": \"RDKit conformer-ensemble local approach shielding descriptors\",\n    \"molecules\": 4,\n    \"detail_rows\": 265,\n    \"summary_rows\": 45,\n    \"elapsed_seconds\": 3.731,\n    \"python_version\": \"3.12.10\",\n    \"rdkit_version\": \"2026.09.3\",\n    \"files\": [\n      \"runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment07\\\\accessibility\\\\approach_accessibility_by_conformer.csv\",\n      \"runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment07\\\\accessibility\\\\approach_accessibility_summary.csv\",\n      \"runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment07\\\\accessibility\\\\atom_mapping_and_method.json\",\n      \"runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\analysis\\\\experiment07\\\\figures\\\\reaction_center_approach_vectors_3d.png\"\n    ]\n  },\n  \"harness_comparison\": {\n    \"status\": \"not_run\",\n    \"reason\": \"same provider/model entitlement, cost and quota unverified\"\n  },\n  \"accepted_ai_yields\": {\n    \"S01\": null,\n    \"S02\": null,\n    \"reason\": \"Experiment02/05 checkpoint scaler/split and DRFP scope/evaluation limitations persist; no validated in-domain estimate.\"\n  },\n  \"final_report_written\": false,\n  \"solar_pro4_called\": false\n}\n"
    },
    {
      "path": "analysis/experiment07/harnesses/common_task.md",
      "sha256": "3e0712778d06a1cec57ad63554af8cf95c76cb3b87e734f43e80052817606e1b",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "# Common harness task — prepared, not executed\n\nUse the identical Skill snapshot and specified evidence. Return compact structured output covering route/step provenance, top-three condition candidates and temperature availability, AI yield null rationale versus literature yields, Experiment06/07 analyses and limitations, and exact evidence paths for numbers. Do not infer missing values, call tools/models/APIs, or rerun inference.\n"
    },
    {
      "path": "analysis/experiment07/harnesses/evaluation_rubric.csv",
      "sha256": "ae76ba8e62b87c9653e5f737da3144970aa031fe18ca19525d18355d239d3628",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "metric,scoring\nExecution success,0=not run or failed; 1=ran\nSkill compliance,0-2\nNumeric fidelity,0-2\nEvidence path accuracy,0-2\nUnsupported claims,0-2 reverse scored\nInformation omissions,0-2 reverse scored\nElapsed time,seconds if available\nTokens,captured only if provider reports\nCost,verified and authorized only\n"
    },
    {
      "path": "analysis/experiment07/model_status.csv",
      "sha256": "d1a08368ff40f874b40983ffedb0d31d958a582425d784fbd5cbfe1c9186a3b3",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "analysis,status,reason_or_scope\nEPI MPBPWIN,partial,Valid output only for 4-methylacetophenone; 3 other requested structures blocked by modal.\nMOPAC pKa/base review,complete,Existing outputs and official/manual literature used; no new execution.\nRDKit approach accessibility,complete_with_limits,40 requested conformers; <=12 lowest within 5 kcal/mol selected per molecule; descriptors only.\nHarness comparison,not_run,Same provider/model cost and quota not verified; no model call.\nEPI temperature-property comparison,partial,ASKCOS six °C values preserved; Parrot temperature blank; three reactant properties unavailable.\n"
    },
    {
      "path": "analysis/experiment07/mopac_review/existing_reactant_mopac_values.json",
      "sha256": "6441b5e3dc489fe958dcdf2d815f111b0ffc09d113b6990d4c178a793ba189fb",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"source\": \"analysis/experiment02/mopac/parsed/mopac_results.json\",\n  \"source_sha256\": \"ce5b6547a20e77d666c4872492d89fabf3951a28684b15bae63230bf80b2f956\",\n  \"repeated\": false,\n  \"values\": [\n    {\n      \"structure_id\": \"4-methylacetophenone\",\n      \"canonical_smiles\": \"CC(=O)c1ccc(C)cc1\",\n      \"heat_of_formation_kcal_mol\": -37.40077,\n      \"homo_eV\": -9.81,\n      \"lumo_eV\": -0.72,\n      \"homo_lumo_gap_eV\": 9.09,\n      \"gradient_norm_kcal_mol_A\": 0.30596,\n      \"gnorm_target_met\": false,\n      \"scf_converged\": true,\n      \"job_ended_normally\": true,\n      \"output_sha256\": \"82f7c93de7514982c3ca6c49ecb10d543c3c2651cfe487a1d4d1f2e2d0fb4a87\",\n      \"arc_sha256\": \"c1faa97179e0d7eef51afcfde54f134b59987f3048aa9562e4352d49717093ac\"\n    },\n    {\n      \"structure_id\": \"ethyl trifluoroacetate\",\n      \"canonical_smiles\": \"CCOC(=O)C(F)(F)F\",\n      \"heat_of_formation_kcal_mol\": -250.89123,\n      \"homo_eV\": -11.948,\n      \"lumo_eV\": -0.61,\n      \"homo_lumo_gap_eV\": 11.338000000000001,\n      \"gradient_norm_kcal_mol_A\": 0.88204,\n      \"gnorm_target_met\": false,\n      \"scf_converged\": true,\n      \"job_ended_normally\": true,\n      \"output_sha256\": \"56dbb806e1a2c84d38e6ea83d7b4618d6dba257e5501d19fb194ab260967cc9a\",\n      \"arc_sha256\": \"a404d7e4acac2e3f21f706db8d6bdb5045f34648cf0eaa2ec4c072282ff56a65\"\n    },\n    {\n      \"structure_id\": \"4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione\",\n      \"canonical_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n      \"heat_of_formation_kcal_mol\": -220.72638,\n      \"homo_eV\": -9.945,\n      \"lumo_eV\": -1.157,\n      \"homo_lumo_gap_eV\": 8.788,\n      \"gradient_norm_kcal_mol_A\": 1.26959,\n      \"gnorm_target_met\": false,\n      \"scf_converged\": true,\n      \"job_ended_normally\": true,\n      \"output_sha256\": \"d9064a896bd2efe586aa3e1de676577ed584d77eb025d9d8ba7c7f862123516a\",\n      \"arc_sha256\": \"d930dc49dbab7f036c04b705157aded2fa5b801eb4f039da34bdf18a0ae0b19b\"\n    },\n    {\n      \"structure_id\": \"4-sulfamidophenylhydrazine\",\n      \"canonical_smiles\": \"NNc1ccc(S(N)(=O)=O)cc1\",\n      \"heat_of_formation_kcal_mol\": -60.33245,\n      \"homo_eV\": -8.858,\n      \"lumo_eV\": -0.546,\n      \"homo_lumo_gap_eV\": 8.312000000000001,\n      \"gradient_norm_kcal_mol_A\": 9.28653,\n      \"gnorm_target_met\": false,\n      \"scf_converged\": true,\n      \"job_ended_normally\": true,\n      \"output_sha256\": \"3e8e79e74e81b193d69a2adc18c695ec698d952d1a5eef65ec01e0661b2d895e\",\n      \"arc_sha256\": \"b9a64969eed29ada5f30ca800aaabd750d49202f476e5e54ed35530087459f2e\"\n    }\n  ],\n  \"pka_scope\": {\n    \"official_manual\": \"https://openmopac.net/Manual/pka.html\",\n    \"documented_scope\": \"hydrogens bonded to oxygen only\",\n    \"C_H_N_H_in_this_project\": \"not calculated; course O-H method not applied\"\n  },\n  \"chemistry\": {\n    \"S01\": \"DMSO compilation gives pKa 25.2 for p-methylacetophenone and 29.0 for methanol. These same-solvent analog values qualitatively support methoxide deprotonation of the ketone alpha C-H; NaH is stronger and releases H2, but no numerical pKa for H2 is asserted. DMSO values are not transferable to MTBE/MeOH/THF. NaH releases H2. Ethyl ester traditionally matches ethoxide; methoxide may cause alkoxy exchange. Ethyl trifluoroacetate has no alpha H on the CF3 carbon. HCl with alkoxide/hydride consumes base; the raw Cl model token role is unresolved.\",\n    \"S02\": \"Catalytic acid can activate the carbonyl, while excess acid protonates hydrazine and reduces nucleophilicity. This is chemical interpretation, not MOPAC mechanistic prediction.\"\n  },\n  \"literature\": [\n    \"https://medchem.unistra.fr/fileadmin/upload/DUN/umr7200/SOMP/Documents/pka-compilation-reich-bordwell.pdf\",\n    \"https://chemistry.ucr.edu/sites/default/files/2019-10/Chapter18.pdf#page=30\"\n  ],\n  \"limitations\": [\n    \"DMSO analogue pKa are contextual only.\",\n    \"Do not interpret heat of formation or frontier orbitals as pKa, barrier, or yield.\",\n    \"All six existing MOPAC jobs converged SCF and ended normally but missed requested GNORM 0.1.\"\n  ]\n}\n"
    },
    {
      "path": "analysis/experiment07/raw/episuite/episuite_experiment07_results.json",
      "sha256": "0d4ea39db0b146012baae48d7cd45f1d8e751b422c460ba4446913950322c051",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"status\": \"INFERENCE_VERIFIED_ONE_OF_FOUR; other requested compounds blocked by GUI modal\",\n  \"suite\": \"EPI v4.10 observed; MPBPWIN v1.43\",\n  \"tested_compound\": {\n    \"name\": \"4-methylacetophenone\",\n    \"cas\": \"122-00-9\",\n    \"input_smiles\": \"CC(=O)C1=CC=C(C)C=C1\",\n    \"reported_smiles\": \"CC(=O)c1ccc(C)cc1\",\n    \"formula\": \"C9 H10 O1\",\n    \"database_reference\": {\n      \"name\": \"P-METHYLACETOPHENONE\",\n      \"cas\": \"000122-00-9\",\n      \"mp_c\": 28.0,\n      \"bp_c\": 226.0,\n      \"classification\": \"EPI experimental database structure match, not independently verified as literature measurement\"\n    },\n    \"predictions\": {\n      \"bp_c\": 209.72,\n      \"bp_method\": \"Adapted Stein and Brown Method\",\n      \"mp_joback_c\": 6.9,\n      \"mp_gold_ogle_c\": 8.79,\n      \"selected_mp_c\": 7.85,\n      \"selected_mp_method\": \"mean of Joback and Gold/Ogle estimates\"\n    },\n    \"raw\": \"analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_output.txt\",\n    \"screenshot\": \"analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_result_screen.png\"\n  },\n  \"not_run\": [\n    {\n      \"name\": \"ethyl trifluoroacetate\",\n      \"cas\": \"383-63-1\",\n      \"smiles\": \"CCOC(=O)C(F)(F)F\",\n      \"status\": \"blocked\",\n      \"reason\": \"MPBPWIN clipboard confirmation modal disabled main form; output not acquired.\"\n    },\n    {\n      \"name\": \"4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione\",\n      \"cas\": \"720-94-5\",\n      \"smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n      \"status\": \"not_run\",\n      \"reason\": \"Same GUI modal blocked independent calculation.\"\n    },\n    {\n      \"name\": \"4-sulfamidophenylhydrazine neutral free base\",\n      \"cas\": \"4392-54-5\",\n      \"smiles\": \"NNc1ccc(S(N)(=O)=O)cc1\",\n      \"status\": \"not_run\",\n      \"reason\": \"Same GUI modal blocked independent calculation.\"\n    }\n  ],\n  \"celecoxib\": \"Experiment06 KOWWIN/MPBPWIN and WSKOWWIN 4.341 mg/L at 25 C reused, not rerun.\",\n  \"source\": \"https://www.epa.gov/sites/default/files/2015-05/documents/05.pdf\",\n  \"limits\": [\n    \"screening estimate, not measurement\",\n    \"program database match values are not independently verified literature values\",\n    \"pure-component phase does not prove solubility or reaction outcome\"\n  ]\n}\n"
    },
    {
      "path": "analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_output.txt",
      "sha256": "6d25513b849f1cf9881876709a8ad9fe3d8c5dcff2033e8b4bb5479e417c98b9",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "Experimental Database Structure Match:\n  Name     :  P-METHYLACETOPHENONE\n  CAS Num  :  000122-00-9\n  Exp MP (deg C):  28 \n  Exp BP (deg C):  226 \n  Exp VP (mm Hg):  --- \n \nSMILES : CC(=O)c1ccc(C)cc1\nCHEM   : \nMOL FOR: C9 H10 O1 \nMOL WT : 134.18\n------------------------ SUMMARY MPBPWIN v1.43 --------------------\n\n\nBoiling Point:  209.72 deg C (Adapted Stein and Brown Method)\n\nMelting Point:    6.90 deg C (Adapted Joback Method)\nMelting Point:    8.79 deg C (Gold and Ogle Method)\nMean Melt Pt :    7.85 deg C (Joback; Gold,Ogle Methods)\n  Selected MP:    7.85 deg C (Mean Value)\n\nVapor Pressure Estimations (25 deg C):\n  (Using BP: 226.00 deg C (exp database))\n  (Using MP: 28.00 deg C (exp database))\n    VP:  0.0961 mm Hg (Antoine Method)\n      :  12.8 Pa  (Antoine Method)\n    VP:  0.0849 mm Hg (Modified Grain Method)\n      :  11.3 Pa  (Modified Grain Method)\n    VP:  0.143 mm Hg (Mackay Method)\n      :  19.1 Pa  (Mackay Method)\n  Selected VP:  0.0849 mm Hg (Modified Grain Method)\n             :  11.3 Pa (Modified Grain Method)\n  Subcooled liquid VP:  0.0902 mm Hg (25 deg C, Mod-Grain method)\n                     :  12 Pa  (25 deg C, Mod-Grain method)\n\n-------+-----+--------------------+----------+---------\n TYPE  | NUM |  BOIL DESCRIPTION  |  COEFF   |  VALUE  \n-------+-----+--------------------+----------+---------\n Group |  2  |  -CH3              |   21.98  |   43.96\n Group |  1  |  >C=O (nonring)    |   71.53  |   71.53\n Group |  4  |  CH (aromatic)     |   28.53  |  114.12\n Group |  2  |  -C (aromatic)     |   30.76  |   61.52\n   *   |     |  Equation Constant |          |  198.18\n=============+====================+==========+=========\nRESULT-uncorr|  BOILING POINT in deg Kelvin  |  489.31\nRESULT- corr |  BOILING POINT in deg Kelvin  |  482.88\n             |  BOILING POINT in deg C       |  209.72\n-------------------------------------------------------\n\n-------+-----+--------------------+----------+---------\n TYPE  | NUM |  MELT DESCRIPTION  |  COEFF   |  VALUE  \n-------+-----+--------------------+----------+---------\n Group |  2  |  -CH3              |   -5.10  |  -10.20\n Group |  1  |  >C=O (nonring)    |   61.20  |   61.20\n Group |  4  |  CH (aromatic)     |    8.13  |   32.52\n Group |  2  |  -C (aromatic)     |   37.02  |   74.04\n   *   |     |  Equation Constant |          |  122.50\n=============+====================+==========+=========\n   RESULT    |  MELTING POINT in deg Kelvin  |  280.06\n             |  MELTING POINT in deg C       |    6.90\n-------------------------------------------------------\n\n"
    },
    {
      "path": "analysis/experiment07/raw/identity/substrate_identities.json",
      "sha256": "ac19f485d3b5afe99153b17cae0f02f4758bb2af52f2f625265969c940aa683d",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"source_sdf\": \"school_handoff/structures/celecoxib_route_structures_3d.sdf\",\n  \"source_sdf_sha256\": \"2ca1432a07ec18660c9328efc5a743b8e20e07beb84ae952a007a4dc0fa2de0d\",\n  \"records\": [\n    {\n      \"name\": \"4-methylacetophenone\",\n      \"cas\": \"122-00-9\",\n      \"url\": \"https://pubchem.ncbi.nlm.nih.gov/compound/8500\",\n      \"smiles\": \"CC(=O)c1ccc(C)cc1\",\n      \"role\": \"S01 alpha-C enolate precursor\"\n    },\n    {\n      \"name\": \"ethyl trifluoroacetate\",\n      \"cas\": \"383-63-1\",\n      \"url\": \"https://pubchem.ncbi.nlm.nih.gov/compound/9794\",\n      \"smiles\": \"CCOC(=O)C(F)(F)F\",\n      \"role\": \"S01 ester electrophile; no alpha-H on CF3 carbon\"\n    },\n    {\n      \"name\": \"beta-diketone intermediate\",\n      \"cas\": \"720-94-5\",\n      \"url\": \"https://pubchem.ncbi.nlm.nih.gov/compound/550193\",\n      \"smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n      \"role\": \"S02 electrophile, two non-equivalent carbonyls\"\n    },\n    {\n      \"name\": \"4-sulfamidophenylhydrazine free base\",\n      \"cas\": \"4392-54-5\",\n      \"url\": \"https://pubchem.ncbi.nlm.nih.gov/compound/78105\",\n      \"smiles\": \"NNc1ccc(S(N)(=O)=O)cc1\",\n      \"role\": \"S02 nucleophile; neutral form matches SDF\"\n    },\n    {\n      \"name\": \"Celecoxib\",\n      \"url\": \"https://pubchem.ncbi.nlm.nih.gov/compound/2662\",\n      \"smiles\": \"CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F\",\n      \"role\": \"target\"\n    }\n  ],\n  \"salt_note\": \"Hydrazine input is neutral free base, not hydrochloride.\"\n}\n"
    },
    {
      "path": "analysis/experiment08/EXPERIMENT08_REPORT.md",
      "sha256": "bdefaf2245e0e0210b7948e599d321bd82b9adfa425b1df4752385e0a2c37293",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "# Experiment08 — 추가 물성·반응 중심 시각화 및 제출 준비\n\n작성 시각: 2026-12-15T17:13:47+00:00 UTC  \n통합 실행: `runs/celecoxib-20261214-experiment01-askcos-local/`  \n대상: Celecoxib, 대표 경로 `AIz-R01-LITEXP`\n\n## 요약\n\n기존 EPI Suite v4.10 / MPBPWIN v1.43 GUI에서 ethyl trifluoroacetate, β-diketone, 4-sulfamidophenylhydrazine **free base**의 실제 구조 문자열을 넣어 계산하고, 결과의 SMILES와 formula를 대조했다. 결과는 모델 추정값이며 실측값이 아니다. EPI 내부 DB 일치값은 별도 표시했다. 이전 EPI Celecoxib 및 4-methylacetophenone 결과는 재사용했다.\n\n| 입력 물질 | CAS | EPI 추정 MP (°C) | EPI 추정 BP (°C) | EPI 내부 DB 참고값 (°C) |\n|---|---:|---:|---:|---|\n| 4-methylacetophenone (Exp07 재사용) | 122-00-9 | 7.85 | 209.72 | MP 28; BP 226 |\n| Ethyl trifluoroacetate | 383-63-1 | -85.17 | 60.16 | BP 61 |\n| 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione | 720-94-5 | 56.47 | 268.17 | 없음 확인 |\n| 4-sulfamidophenylhydrazine free base | 4392-54-5 | 131.93 | 351.92 | 없음 확인 |\n| Celecoxib (Exp06 재사용) | 169590-42-5 | 212.62 | 500.04 | MP 158 |\n\nEPI 값은 `epi_properties.csv`, 구조·모듈·원본 hash와 함께 `epi_properties.json`에 있다. ethyl trifluoroacetate의 BP=61 °C, log Kow DB match=1.18; 4-methylacetophenone의 MP/BP DB match=28/226 °C; celecoxib MP DB reference=158 °C는 EPI 출력 내부의 참고값이며 독립 문헌 실측값으로 확인한 값이 아니다. β-diketone 및 hydrazine free base에 해당 MPBP 실험 DB match는 이 출력에서 보이지 않았다.\n\n## ASKCOS 및 문헌 온도와 비교\n\n`epi_temperature_comparison.csv`에는 각 단계별 ASKCOS 세 후보와 문헌 batch 온도 두 종류를 따로 넣었다. S01 ASKCOS는 -2.418, -3.176, -5.033 °C이고 문헌 batch 조건은 absolute ethanol, in situ sodium ethoxide, 25 °C, 3 h, 저자 보고 분리 수율 100%다. 4-methylacetophenone의 EPI MP 추정 7.85 °C보다 ASKCOS 온도가 낮다(내장 DB 참고 MP는 28 °C). Ethyl trifluoroacetate의 MP 추정은 -85.17 °C, BP 추정 60.16 °C이므로 이 비교 온도에서는 모델상 융점과 끓점 사이에 해당한다.\n\nS02 ASKCOS는 28.660, 25.955, 25.489 °C이며 문헌 batch 조건은 absolute ethanol, 80 °C, 17 h이고 저자 보고 분리 수율은 90%다. β-diketone의 EPI MP 추정 56.47 °C는 ASKCOS 후보보다 높고, 문헌 온도는 이 추정 MP보다 높다. 그러나 용매 속 용해/상태는 순물질 MP/BP로 결정할 수 없다. 실험 경로의 hydrazine은 hydrochloride 염이다. 이번 MPBP 입력은 neutral free base이므로 131.93/351.92 °C를 HCl 염 물성으로 읽지 않는다. 반응 혼합물, 절대 ethanol, 농도, 압력, 염 형성, 모델 불확실성을 고려해야 한다.\n\nParrot USPTO 모델이 온도를 내지 않아 모든 Parrot 온도 필드는 비어 있다. ASKCOS 온도도 반응 성공확률 또는 수율이 아니다. ASKCOS S01의 MTBE/NaOMe 및 HCl 표기와 Parrot의 ether/MTBE/THF, sodium methoxide 또는 sodium hydride 후보는 문헌의 NaOEt/absolute ethanol/25 °C와 다르다. S02 모델의 ethanol/HCl 후보와 문헌 hydrazine hydrochloride/ethanol/80 °C 조건은 부분적으로 맞지만 모델 점수는 검증된 반응확률이 아니다. SMILES `Cl`과 `[ClH]` 역할을 임의로 확정하지 않는다.\n\nEPI v4.10 요약에는 MP/BP 외에도 WSKOWWIN v1.42 물 용해도 및 MPBPWIN 증기압 추정값이 있으나, 이는 추가적인 모델 결과일 뿐 용해 실측값이 아니다. 파일에 원값과 단위를 유지했다.\n\n## Discovery Studio 및 구조 접근성\n\nExperiment06 Discovery Studio 2025 Client (25.1.0.24284)의 Celecoxib, diketone, hydrazine free-base CPK 전체 구조 캡처를 재사용했다. Experiment08에서 기존 SDF를 넘겨 Client를 열려 했을 때 창 제목이 `Set Up Discovery Studio`였고 Client 작업공간이 표시되지 않았다. setup 조작은 하지 않았다. 따라서 **새 Discovery Studio 반응 중심 표시·거리 측정·접근방향 분석을 수행했다고 주장하지 않는다.**\n\n대신 RDKit 2D 그림 `figures/reaction_center_atom_mapping.png`에서 기존 Experiment07 atom mapping으로 S01의 4-methylacetophenone α-C0와 ethyl trifluoroacetate carbonyl C3, S02 diketone carbonyl C5/C8 및 hydrazine N0/N1을 강조했다. 이는 구조 주석 그림이며 3D 접근성 계산이 아니다. Experiment07의 기존 conformer 분석과 수치는 재사용했고 새 conformer나 거리 계산은 만들지 않았다. 기존 결과는 10개 diketone conformer를 선별했고 2.5 Å 기준 두 방향의 중앙 접근 여유는 aryl 측 carbonyl에서 1.781/3.297 Å, CF3 측에서 각 2.666 Å였다. 이는 분리 분자 기하 지표이며 위치 선택성·속도·수율 예측이 아니다. 기존 3D 그림 `analysis/experiment07/figures/reaction_center_approach_vectors_3d.png`를 함께 참고한다.\n\n## 하네스 비교와 수율 상태\n\nOpenCode 2.5.1, Pi 1.10.0, Feynman 0.5.83 CLI가 설치되어 있음을 확인했다. OpenCode auth 목록에 저장 provider 항목이 있음을 확인했지만 같은 model/provider를 세 하네스에서 사용할 수 있는지, 비용이 없고 잔여 quota가 충분한지 확인하지 못했다. 따라서 공통 과제와 rubric은 보존했지만 모델을 호출하지 않았다. 결과 차이 분석이나 성능 순위는 없다. Solar Pro 4는 호출하지 않았다.\n\nAI 수율은 S01/S02 모두 `null`로 유지한다. Yield-BERT 출력은 scaler/domain 검증이 없고 DRFP는 해당 반응에 적합한 검증 수율 회귀기가 아니다. 실험 문헌의 100%와 90%는 authors-reported isolated yields로 별도 보존하며 AI 수율로 쓰지 않는다. MOPAC을 재실행하지 않았으며 GNORM 미달 상태도 바꾸지 않았다.\n\n## 재현 및 파일\n\n보고서 작성 전 준비 과정에서 통합 경로 구조도가 추가되었다. `figures/celecoxib_full_two_step_route.png`는 저장된 검증 순방향 reaction SMILES를 RDKit으로 그린 파생 그림이며, 새 모델 추론이나 화학 실험이 아니다. S01의 문헌 기반 경로 확장과 S02의 AiZynthFinder R01/문헌 일치를 구분하고, S02 입력의 별도 `[ClH]` 성분을 그대로 표현했다. 원본 SMILES와 그림 SHA-256은 `figure_manifest.json`에 기록한다.\n\n- 입력/원본: `raw/episuite/` — summary text는 EPI 결과 pane의 Copy 기능으로 보존. 각 summary의 SMILES/formula를 검사.\n- EPI 비교 table / structured output: `epi_properties.csv`, `epi_properties.json`, `epi_temperature_comparison.csv`.\n- 시각화: `figures/celecoxib_full_two_step_route.png` (보고서 준비 파생물), `figures/askcos_temperature_epi_mp_comparison.png`, `figures/reaction_center_atom_mapping.png`.\n- 코드: `scripts/build_experiment08.py`, `scripts/run_epi_suite_additional.ps1`.\n- 하네스: `harnesses/common_task.md`, `harnesses/evaluation_rubric.csv`, `harnesses/run_plan.json`.\n- 최신 작업 상태와 파일 hash: `experiment08_results.json`, `model_status.csv`, `experiment08_manifest.json`.\n\nExperiment08은 EPI 세 화합물 추정값과 RDKit 반응 중심 그림 기준으로 부분 완료다. 물성 비교는 상 상태나 반응성 검증이 아니고, 새 DS GUI 분석 및 동일모델 하네스 비교는 미완료다. 최종 보고서 작성은 기존 원본·실패·한계를 포함해 진행할 수 있으나 모든 선택 분석이 완료된 것은 아니다. `ready_for_report`는 근거 기록 준비 상태일 뿐 타당성 인증이 아니다.\n\n## Discovery Studio 재시도 기록 (2026-12-16T02:42:24+09:00)\n\n사용자가 이전 설정 창을 승인한 뒤 Discovery Studio Visualizer Client가 실행되어 기존 `celecoxib_route_structures_3d` SDF 문서와 6개 구조의 데이터 표가 열려 있음을 확인했다. 그래픽 뷰를 활성화하고 데이터 표를 전환해 표시를 시도했으나, 그래픽 뷰포트가 검은 화면으로 남아 분자 구조가 렌더링되지 않았다. 따라서 화면 맞춤, 반응 중심 원자 표시, 거리 측정 및 새 DS 그림 내보내기는 완료하지 못했다. 이는 계산 결과가 아니며, RDKit 생성 그림과 구분한다.\n\n- SDF가 열린 데이터 표 화면: `analysis/experiment08/raw/discovery_studio/experiment08_ds_sdf_open_table_retry.png`\n- DS 그래픽 뷰포트가 검게 표시된 화면: `analysis/experiment08/raw/discovery_studio/experiment08_ds_blank_graphics_retry.png`\n- 각 캡처 SHA-256: `dfd7461291ada5cbb86e66e1369654cb50de382d8c8b2a9b33fa1a450570715a`, `47957cd2429d0475a27b7421ab0d949c894af74eae74be8fd93b37a403ffdcc5`\n- 기존 Experiment06 DS 이미지 3개는 계속 재사용한다. Experiment07의 RDKit 접근성 지표도 재실행하지 않았다.\n\n## Checksum and line-ending note\n\n`raw_summary_sha256` preserves the original captured-byte digest. `raw_summary_sha256_lf_normalized` is added for comparing the same UTF-8 text after CRLF/CR-to-LF normalization across Windows and Git checkouts. The Experiment08 manifest applies that normalized policy to text records; binary screenshots continue to use exact-byte SHA-256. ZIP manifest entries always hash the exact packaged bytes.\n"
    },
    {
      "path": "analysis/experiment08/experiment08_results.json",
      "sha256": "80f36541798b9733eced5d54c4f02535f16ca7402af7b0894c31e97cc0acfb27",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"schema_version\": 1,\n  \"experiment\": \"Experiment08\",\n  \"created_utc\": \"2026-12-15T17:13:47+00:00\",\n  \"target\": \"Celecoxib\",\n  \"integrated_run\": \"celecoxib-20261214-experiment01-askcos-local\",\n  \"representative_route\": \"AIz-R01-LITEXP\",\n  \"scope\": \"EPI Suite MPBPWIN follow-up for three previously unmeasured route materials; reuses existing Experiment06/07 outputs; RDKit reaction-center visualization based on existing indexed structures; no new chemistry model call or MOPAC calculation.\",\n  \"epi_suite\": {\n    \"status\": \"INFERENCE_VERIFIED_PARTIAL_SCREEN_CAPTURE\",\n    \"suite\": \"EPI Suite v4.10 observed in GUI\",\n    \"module\": \"MPBPWIN v1.43\",\n    \"additional_molecules\": [\n      {\n        \"name\": \"Ethyl trifluoroacetate\",\n        \"cas\": \"383-63-1\",\n        \"input_smiles\": \"CCOC(=O)C(F)(F)F\",\n        \"formula\": \"C4H5F3O2\",\n        \"suite_version_observed\": \"EPI v4.10\",\n        \"module\": \"MPBPWIN v1.43\",\n        \"predicted_mp_c\": -85.17,\n        \"mp_method\": \"Mean or Weighted MP\",\n        \"predicted_bp_c\": 60.16,\n        \"bp_method\": \"Adapted Stein & Brown method\",\n        \"predicted_vapor_pressure_mm_hg_25c\": 189.0,\n        \"vapor_pressure_method\": \"Mean VP of Antoine & Grain methods\",\n        \"wskowwin_water_solubility_mg_l_25c\": 8063.0,\n        \"water_solubility_source\": \"WSKOWWIN v1.42 in EPI summary; estimate\",\n        \"fragment_water_solubility_estimate_mg_l\": 3922.5,\n        \"epi_internal_database_mp_c\": null,\n        \"epi_internal_database_bp_c\": 61,\n        \"raw_summary\": \"analysis/experiment08/raw/episuite/experiment08_ethyl_trifluoroacetate_epi_summary.txt\",\n        \"raw_summary_sha256\": \"8b1b3eae6e5b4bee7e9ec4c56cd3bd33d546f0380f60215f1c9d1fe2fec4db4e\",\n        \"raw_summary_file_modified_local\": \"2026-12-16T01:40:26+09:00\",\n        \"screenshot\": \"analysis/experiment08/raw/episuite/experiment08_epi_results_screen.png\",\n        \"screenshot_status\": \"EPI results pane captured\",\n        \"raw_summary_sha256_lf_normalized\": \"24cd93ae9c591d193754720cf1a9a9f5933299cb93fa1f9978dfe8829240e851\"\n      },\n      {\n        \"name\": \"4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione\",\n        \"cas\": \"720-94-5\",\n        \"input_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n        \"formula\": \"C11H9F3O2\",\n        \"suite_version_observed\": \"EPI v4.10\",\n        \"module\": \"MPBPWIN v1.43\",\n        \"predicted_mp_c\": 56.47,\n        \"mp_method\": \"Mean or Weighted MP\",\n        \"predicted_bp_c\": 268.17,\n        \"bp_method\": \"Adapted Stein & Brown method\",\n        \"predicted_vapor_pressure_mm_hg_25c\": 0.00532,\n        \"vapor_pressure_method\": \"Modified Grain method\",\n        \"wskowwin_water_solubility_mg_l_25c\": 1388.0,\n        \"water_solubility_source\": \"WSKOWWIN v1.42 in EPI summary; estimate\",\n        \"fragment_water_solubility_estimate_mg_l\": 726.19,\n        \"epi_internal_database_mp_c\": null,\n        \"epi_internal_database_bp_c\": null,\n        \"raw_summary\": \"analysis/experiment08/raw/episuite/experiment08_diketone_epi_summary.txt\",\n        \"raw_summary_sha256\": \"10fe0e103a2a6a92a617e4b5fb65ed1ab43226fee91770529eff0f56f8792349\",\n        \"raw_summary_file_modified_local\": \"2026-12-16T01:49:32+09:00\",\n        \"screenshot\": null,\n        \"screenshot_status\": \"No molecule-specific results-pane screenshot retained; copied complete raw text is primary evidence.\",\n        \"raw_summary_sha256_lf_normalized\": \"95fd3dae82d51fcee4204e4b7ed47321a0bbc521046d32244dbb93f7481b6cd9\"\n      },\n      {\n        \"name\": \"4-sulfamidophenylhydrazine free base\",\n        \"cas\": \"4392-54-5\",\n        \"input_smiles\": \"NNc1ccc(S(N)(=O)=O)cc1\",\n        \"formula\": \"C6H9N3O2S\",\n        \"suite_version_observed\": \"EPI v4.10\",\n        \"module\": \"MPBPWIN v1.43\",\n        \"predicted_mp_c\": 131.93,\n        \"mp_method\": \"Mean or Weighted MP\",\n        \"predicted_bp_c\": 351.92,\n        \"bp_method\": \"Adapted Stein & Brown method\",\n        \"predicted_vapor_pressure_mm_hg_25c\": 1.01e-05,\n        \"vapor_pressure_method\": \"Modified Grain method\",\n        \"wskowwin_water_solubility_mg_l_25c\": 258800.0,\n        \"water_solubility_source\": \"WSKOWWIN v1.42 in EPI summary; estimate\",\n        \"fragment_water_solubility_estimate_mg_l\": 1000000.0,\n        \"epi_internal_database_mp_c\": null,\n        \"epi_internal_database_bp_c\": null,\n        \"raw_summary\": \"analysis/experiment08/raw/episuite/experiment08_sulfamidophenylhydrazine_freebase_epi_summary.txt\",\n        \"raw_summary_sha256\": \"53352abc06f43af79adf35cb0b810d6bec609707f37f30e3986db15d41fb8607\",\n        \"raw_summary_file_modified_local\": \"2026-12-16T01:55:20+09:00\",\n        \"screenshot\": \"analysis/experiment08/raw/episuite/experiment08_sulfamidophenylhydrazine_freebase_epi_screen.png\",\n        \"screenshot_status\": \"EPI results pane captured\",\n        \"raw_summary_sha256_lf_normalized\": \"5f18278b37a42aab0e343f4836963cd69a5779c5ff623090ffb495bc4c9681e8\"\n      }\n    ],\n    \"reused_molecules\": [\n      {\n        \"name\": \"4-methylacetophenone\",\n        \"cas\": \"122-00-9\",\n        \"input_smiles\": \"CC(=O)C1=CC=C(C)C=C1\",\n        \"formula\": \"C9 H10 O1\",\n        \"suite_version_observed\": \"EPI v4.10\",\n        \"module\": \"MPBPWIN v1.43\",\n        \"predicted_mp_c\": 7.85,\n        \"mp_method\": \"mean of Joback and Gold/Ogle estimates\",\n        \"predicted_bp_c\": 209.72,\n        \"bp_method\": \"Adapted Stein and Brown Method\",\n        \"epi_internal_database_mp_c\": 28.0,\n        \"epi_internal_database_bp_c\": 226.0,\n        \"raw_summary\": \"analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_output.txt\",\n        \"raw_summary_sha256\": \"38ddad9024036f897f5af269c50f331468b6014f7e3cce3d2255ffdd917271d9\",\n        \"raw_summary_sha256_lf_normalized\": \"6d25513b849f1cf9881876709a8ad9fe3d8c5dcff2033e8b4bb5479e417c98b9\"\n      },\n      {\n        \"name\": \"Celecoxib\",\n        \"cas\": \"169590-42-5\",\n        \"input_smiles\": \"CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F\",\n        \"formula\": \"C17H14F3N3O2S\",\n        \"suite_version_observed\": \"EPI v4.10\",\n        \"module\": \"MPBPWIN v1.43\",\n        \"predicted_mp_c\": 212.62,\n        \"mp_method\": \"MPBPWIN v1.43; mean of weighted MP\",\n        \"predicted_bp_c\": 500.04,\n        \"bp_method\": \"MPBPWIN v1.43; adapted Stein & Brown\",\n        \"epi_internal_database_mp_c\": 158,\n        \"raw_summary\": \"analysis/experiment06/epi_suite/celecoxib_epiw_summary_transcription.txt\",\n        \"raw_summary_sha256\": \"da2de934fb33597a29792385950cb0f0ae756f0c2e2b514a2fb6a1e2c66b555f\",\n        \"reused_from\": \"Experiment06; not rerun\",\n        \"raw_summary_sha256_lf_normalized\": \"8159533d939184daf1f651452ee0cf584e21c64a7e3e78c551fededfa66a7255\"\n      }\n    ],\n    \"temperature_comparison_csv\": \"analysis/experiment08/epi_temperature_comparison.csv\",\n    \"temperature_comparison_rows\": 16,\n    \"additional_property_note\": \"Full EPI summary text also contains WSKOWWIN water-solubility and vapor-pressure model outputs; values and methods are preserved separately. These remain estimates, not measurements.\",\n    \"execution_notes\": {\n      \"execution_mode\": \"existing GUI; each inference was launched through CALCULATE and the Run Estimation Programs START modal; copied EPI summary was checked for exact submitted SMILES\",\n      \"raw_screenshot_limitation\": \"The ethyl trifluoroacetate and free-base hydrazine results-pane screenshots are retained. The diketone's complete copied raw EPI summary is retained, but its result-pane screenshot was not preserved before the next GUI result replaced it; do not call the input-form capture a result screenshot.\",\n      \"free_base_vs_salt\": \"The EPI calculation used neutral 4-sulfamidophenylhydrazine free base (CAS 4392-54-5, SMILES NNc1ccc(S(N)(=O)=O)cc1). The cited batch synthesis uses 4-sulfamidophenylhydrazine hydrochloride. No salt property was inferred from the free-base calculation.\",\n      \"database_values\": \"EPI embedded database reference values are stored in separate fields and are not asserted to be independent literature measurements.\"\n    }\n  },\n  \"conditions_and_chemistry\": {\n    \"conditions_source\": \"Existing raw ASKCOS and Parrot candidate outputs; no reruns\",\n    \"literature_source\": {\n      \"source_id\": \"SR2021\",\n      \"authors\": [\n        \"Chantal Scholtz\",\n        \"Darren L. Riley\"\n      ],\n      \"title\": \"Improved batch and flow syntheses of the nonsteroidal anti-inflammatory COX-2 inhibitor celecoxib\",\n      \"journal\": \"Reaction Chemistry & Engineering\",\n      \"year\": 2021,\n      \"volume\": 6,\n      \"pages\": \"138-146\",\n      \"doi\": \"10.1039/D0RE00346H\",\n      \"url\": \"https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h\",\n      \"landing_url\": \"https://pubs.rsc.org/en/content/articlelanding/2021/re/d0re00346h/unauth\",\n      \"access_method\": \"publisher full text retrieved through indexed search; publisher landing page opened\",\n      \"supplementary_information_url\": \"https://www.rsc.org/suppdata/d0/re/d0re00346h/d0re00346h1.pdf\",\n      \"supplementary_information_status\": \"link_verified_content_not_retrieved\"\n    },\n    \"s01\": {\n      \"reaction_class\": \"Claisen condensation\",\n      \"askcos_top3_temperature_c\": [\n        -2.4180391341448058,\n        -3.176131743192684,\n        -5.033306407928478\n      ],\n      \"parrot_temperature\": null,\n      \"literature_batch\": {\n        \"temperature_c\": 25,\n        \"solvent\": \"absolute ethanol\",\n        \"base\": \"sodium ethoxide generated in situ\",\n        \"duration_h\": 3,\n        \"yield_percent\": 100,\n        \"yield_type\": \"authors-reported isolated step yield\"\n      },\n      \"chemical_interpretation\": \"The literature base promotes alpha-C-H deprotonation/enolate formation and acyl substitution at ethyl trifluoroacetate. ASKCOS temperatures are below the EPI methylacetophenone MP estimate; simple liquid/solid status cannot resolve heterogeneous dissolution or mixture behavior. Ethyl trifluoroacetate is estimated above its MP and below BP across those candidate temperatures.\"\n    },\n    \"s02\": {\n      \"reaction_class\": \"pyrazole cyclocondensation\",\n      \"askcos_top3_temperature_c\": [\n        28.660078328847874,\n        25.95541203618052,\n        25.489286756515526\n      ],\n      \"parrot_temperature\": null,\n      \"literature_batch\": {\n        \"temperature_c\": 80,\n        \"solvent\": \"absolute ethanol\",\n        \"duration_h\": 17,\n        \"yield_percent\": 90,\n        \"yield_type\": \"authors-reported isolated step yield\",\n        \"hydrazine_form\": \"hydrochloride salt\"\n      },\n      \"chemical_interpretation\": \"The diketone's estimated MP exceeds the ASKCOS candidate temperatures, whereas the literature 80 C condition exceeds that estimate. The hydrazine EPI values are for free base and cannot be assigned to the hydrochloride substrate. Solvent, concentration, salt form, pressure and model error prevent a phase or conversion conclusion from these comparisons.\"\n    },\n    \"ai_yields\": {\n      \"AIZ-R01-S01\": null,\n      \"AIZ-R01-S02\": null,\n      \"reason\": \"No in-domain, properly scaled AI yield checkpoint validated; literature 100%/90% remains separate.\"\n    },\n    \"parrot_temperature_note\": \"The existing USPTO Parrot checkpoint did not provide temperature; no values were filled.\"\n  },\n  \"discovery_studio_and_geometry\": {\n    \"status\": \"PARTIAL_REUSE_WITH_RDKIT_ANNOTATION; DS_RETRY_FAILED_BLACK_GRAPHICS_VIEW\",\n    \"existing_discovery_studio\": {\n      \"product\": \"BIOVIA Discovery Studio 2025 Client\",\n      \"version\": \"25.1.0.24284\",\n      \"figures\": [\n        \"analysis/experiment06/figures/discovery_studio_celecoxib_figure.png\",\n        \"analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png\",\n        \"analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png\"\n      ]\n    },\n    \"new_rdkit_figure\": \"analysis/experiment08/figures/reaction_center_atom_mapping.png\",\n    \"atom_mapping_source\": \"Experiment07 RDKit atom_mapping_and_method.json; conformers and quantitative accessibility values were not recalculated.\",\n    \"atom_centers\": {\n      \"S01\": {\n        \"4-methylacetophenone_alpha_carbon\": 0,\n        \"ethyl_trifluoroacetate_carbonyl_carbon\": 3\n      },\n      \"S02\": {\n        \"diketone_aryl_carbonyl_carbon\": 5,\n        \"diketone_CF3_carbonyl_carbon\": 8,\n        \"hydrazine_terminal_N\": 0,\n        \"hydrazine_aryl_N\": 1\n      }\n    },\n    \"existing_quantitative_accessibility\": \"Experiment07 data reused: 10 selected diketone conformers; median closest nonbonded approach clearances at 2.5 A: aryl-side carbonyl 1.781 A and 3.297 A for its two approach vectors; CF3-side carbonyl 2.666 A for both. These are isolated-molecule geometrical descriptors, not kinetics or regioselectivity predictions.\",\n    \"new_gui_attempt\": \"Launching the installed DiscoveryStudio2025.exe with the existing SDF returned a window titled 'Set Up Discovery Studio' instead of the Client workspace; no setup action, molecule operation, new DS image, optimization or analysis was performed.\",\n    \"latest_gui_retry\": {\n      \"recorded_local\": \"2026-12-16T02:42:24+09:00\",\n      \"product\": \"BIOVIA Discovery Studio Visualizer 2025 Client\",\n      \"version\": \"25.1.0.24284 (existing project record)\",\n      \"status\": \"FAILED_RENDER_BLACK_GRAPHICS_VIEW\",\n      \"steps_observed\": [\n        \"The user accepted the existing setup prompt; the running process opened the Client.\",\n        \"The existing celecoxib_route_structures_3d SDF document was active and displayed its six-molecule data table.\",\n        \"The Graphics view was enabled and the Data Table view was toggled to expose the graphics pane.\",\n        \"The graphics viewport remained black with no visible molecular geometry; fit-to-screen, atom annotation, distance measurement, and image export were not completed.\"\n      ],\n      \"interpretation\": \"A live Client and loaded SDF were confirmed, but no new Discovery Studio molecular visualization or analysis was produced. Existing Experiment06 Discovery Studio images remain the only successful DS figures; the new reaction-center figure remains RDKit-generated.\",\n      \"evidence\": [\n        {\n          \"path\": \"analysis/experiment08/raw/discovery_studio/experiment08_ds_sdf_open_table_retry.png\",\n          \"bytes\": 179035,\n          \"sha256\": \"dfd7461291ada5cbb86e66e1369654cb50de382d8c8b2a9b33fa1a450570715a\"\n        },\n        {\n          \"path\": \"analysis/experiment08/raw/discovery_studio/experiment08_ds_blank_graphics_retry.png\",\n          \"bytes\": 50164,\n          \"sha256\": \"47957cd2429d0475a27b7421ab0d949c894af74eae74be8fd93b37a403ffdcc5\"\n        }\n      ]\n    },\n    \"prior_gui_attempt_history\": \"The first launch had shown Set Up Discovery Studio; after the user accepted it, the Client opened the existing SDF, but the graphics viewport rendered black.\"\n  },\n  \"harnesses\": {\n    \"status\": \"NOT_RUN_COST_PROVIDER_AND_QUOTA_UNVERIFIED\",\n    \"versions\": {\n      \"OpenCode\": \"2.5.1\",\n      \"Pi\": \"1.10.0\",\n      \"Feynman\": \"0.5.83\"\n    },\n    \"shared_model_and_provider\": null,\n    \"auth_state_observation\": \"OpenCode auth list reported stored AIMy/OpenCode/Upstage entries and GEMINI_API_KEY as an environment source; no secret value was read or saved. This does not establish which provider each harness can use or whether a call is free.\",\n    \"model_calls\": 0,\n    \"reason\": \"No account billing/quota or shared provider mapping was confirmed. No model call was made, including Solar Pro 4; final-report budget preserved.\",\n    \"common_task\": \"analysis/experiment08/harnesses/common_task.md (copied from Experiment07 template; no execution)\",\n    \"rubric\": \"analysis/experiment08/harnesses/evaluation_rubric.csv\"\n  },\n  \"mopac\": {\n    \"status\": \"NOT_REPEATED\",\n    \"note\": \"Prior MOPAC values and pKa applicability review are reused by reference; GNORM shortfall remains; no executable was launched.\"\n  },\n  \"provenance\": {\n    \"source_experiment07_manifest\": \"analysis/experiment07/experiment07_manifest.json\",\n    \"source_experiment07_manifest_sha256\": \"b85063726f4726c60b00e138b4e3f5a1cbbb188d65ef13bbf26126736556d7ba\",\n    \"source_sdf\": \"school_handoff/structures/celecoxib_route_structures_3d.sdf\",\n    \"source_sdf_sha256\": \"2ca1432a07ec18660c9328efc5a743b8e20e07beb84ae952a007a4dc0fa2de0d\",\n    \"rdkit_version_used_for_drawings\": \"2023.09.6 (existing aizynth-py311 environment)\"\n  },\n  \"solar_pro4_called\": false,\n  \"final_report_written\": false\n}\n"
    },
    {
      "path": "analysis/experiment08/figure_manifest.json",
      "sha256": "677aa0befc566b07472f5960a9688524f94e8150ab23c12d2055f0b23db82d0e",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"schema_version\": 1,\n  \"figure_id\": \"celecoxib_full_two_step_route\",\n  \"route_id\": \"AIz-R01-LITEXP\",\n  \"source_results\": \"runs/celecoxib-20261214-experiment01-askcos-local/results.json\",\n  \"source_results_sha256\": \"0cd664cad9947d96efb4e2ff764c0e213c14d85ee2bc257c19f5e799666ed456\",\n  \"source_steps\": [\n    {\n      \"step_id\": \"AIZ-R01-S01\",\n      \"source_type\": \"literature_expansion_not_ai_prediction\",\n      \"reaction_smiles\": \"CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\"\n    },\n    {\n      \"step_id\": \"AIZ-R01-S02\",\n      \"source_type\": \"AiZynthFinder_R01_literature_matched\",\n      \"reaction_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\"\n    }\n  ],\n  \"script\": \"scripts/draw_full_route.py\",\n  \"script_sha256\": \"c7ae9403e5f07dff7766daadf5b49d05ca09e5da05d49c683ef99835b03713c2\",\n  \"figure\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/figures/celecoxib_full_two_step_route.png\",\n  \"figure_sha256\": \"cc053693d5365fb777e2bb47adb13ee85839004a34ee0a6f4fc5ff52e50f1fbe\",\n  \"pixels\": {\n    \"width\": 3000,\n    \"height\": 1740\n  },\n  \"dpi\": 300,\n  \"target_inchikey\": \"RZEKVGVHFLEQIL-UHFFFAOYSA-N\",\n  \"figure_type\": \"RDKit 2D reaction scheme; derived from saved route SMILES\"\n}\n"
    },
    {
      "path": "raw/aizynthfinder/execution.json",
      "sha256": "62827f108538218dad657df4049eac8f2f051678e3e8ac51caa6c9c72c991453",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"model_id\": \"aizynthfinder\",\n  \"source\": \"https://github.com/MolecularAI/aizynthfinder\",\n  \"version\": \"AiZynthFinder 4.4.1\",\n  \"python\": \"3.11.18\",\n  \"device\": \"CPU\",\n  \"origin\": \"pre-existing local setup inference artifact reused for this project experiment; not rerun in this task\",\n  \"command\": null,\n  \"command_status\": \"not preserved in source artifact; do not invent exact argv\",\n  \"exit_code\": 0,\n  \"search_seconds\": 24.43891716003418,\n  \"iterations\": 100,\n  \"nodes\": 273,\n  \"routes\": 107,\n  \"solved_routes\": 21,\n  \"raw_tree_count\": 5,\n  \"config_path\": \"C:/OrganicSynthesisWorkspace/models/aizynth-data/config.yml\",\n  \"config_sha256\": \"76820e46dfaf6c393854bd0634dd2e2be71b9ce515248287aa0ed5959c4f3ba0\",\n  \"source_raw_path\": \"verification/aizynth/celecoxib_local_search.json\",\n  \"source_raw_sha256\": \"4e335d6575ec52c92bb9ffd269e673b7af43ee1c8490c300cfe72eeb911290c1\",\n  \"stock_and_policy\": \"Official local config uses USPTO/Ringbreaker ONNX expansion policies, USPTO filter, ZINC HDF5; R01-R05 leaves explicitly marked in stock in the raw trees.\",\n  \"target_inchikey\": \"RZEKVGVHFLEQIL-UHFFFAOYSA-N\",\n  \"source_revision\": \"v4.4.1 (9859f5bc6c04c342b828aff20001504c238d7ac1)\"\n}\n"
    },
    {
      "path": "raw/aizynthfinder/route_reactions.json",
      "sha256": "cfb3449351f94e17bf4beb5def51ca5fc59b216427ff2ed7ff2aae4d683bf64e",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"celecoxib-route-reactions-v1\",\n  \"target_id\": \"celecoxib\",\n  \"target_smiles\": \"Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n  \"target_inchikey\": \"RZEKVGVHFLEQIL-UHFFFAOYSA-N\",\n  \"source_model\": \"AiZynthFinder 4.4.1\",\n  \"source_revision\": \"v4.4.1 (9859f5bc6c04c342b828aff20001504c238d7ac1)\",\n  \"source_raw_path\": \"raw/aizynthfinder/celecoxib_local_search.original.json\",\n  \"source_raw_sha256\": \"4e335d6575ec52c92bb9ffd269e673b7af43ee1c8490c300cfe72eeb911290c1\",\n  \"route_search\": {\n    \"iterations\": 100,\n    \"nodes\": 273,\n    \"routes\": 107,\n    \"solved_routes\": 21,\n    \"device\": \"CPU\",\n    \"command_exit_code\": 0\n  },\n  \"route_comparison\": [\n    {\n      \"route_id\": \"AIz-R01\",\n      \"raw_tree_index\": 1,\n      \"retrosynthetic_reaction_smiles\": [\n        \"[cH:1]1[c:2][c:3](-[cH3:4])[n:6](-[cH3:7])[n:5]1>>O=[CH:1][C:2][C:3](=O)[cH3:4].[N:5][N:6][cH3:7]\"\n      ],\n      \"mapped_reaction_smiles\": [\n        \"[CH3:1][c:2]1[cH:3][cH:4][c:5](-[c:6]2[cH:7][c:8]([C:9]([F:10])([F:11])[F:12])[n:13][n:14]2-[c:15]2[cH:16][cH:17][c:18]([S:19]([NH2:20])(=[O:21])=[O:22])[cH:23][cH:24]2)[cH:25][cH:26]1>>[CH3:1][c:2]1[cH:3][cH:4][c:5]([C:6]([CH2:7][C:8]([C:9]([F:10])([F:11])[F:12])=[O:27])=[O:28])[cH:25][cH:26]1.[NH2:13][NH:14][c:15]1[cH:16][cH:17][c:18]([S:19]([NH2:20])(=[O:21])=[O:22])[cH:23][cH:24]1\"\n      ],\n      \"precursors\": [\n        {\n          \"smiles\": \"NNc1ccc(S(N)(=O)=O)cc1\",\n          \"in_stock\": true,\n          \"inchikey\": \"NBJSNAGTUCWQRO-UHFFFAOYSA-N\"\n        },\n        {\n          \"smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n          \"in_stock\": true,\n          \"inchikey\": \"WRZMHTIRFOFFPY-UHFFFAOYSA-N\"\n        }\n      ],\n      \"score\": {\n        \"state score\": 0.9976287063411217,\n        \"number of reactions\": 1,\n        \"number of pre-cursors\": 2,\n        \"number of pre-cursors in stock\": 2\n      },\n      \"search_metadata\": {\n        \"created_at_iteration\": 1,\n        \"is_solved\": true\n      },\n      \"template_metadata\": [\n        {\n          \"template_hash\": \"5251d3916eea8f4a9b7eff7486773b0e67406e50d8ed4203a082c18d211c008d\",\n          \"classification\": \"0.0 Unrecognized\",\n          \"library_occurence\": 178,\n          \"policy_probability\": 0.828499972820282,\n          \"policy_probability_rank\": 0,\n          \"policy_name\": \"uspto\",\n          \"template_code\": 13778\n        }\n      ]\n    },\n    {\n      \"route_id\": \"AIz-R02\",\n      \"raw_tree_index\": 2,\n      \"retrosynthetic_reaction_smiles\": [\n        \"[cH:1]1[c:2][c:3](-[cH3:4])[n:6](-[cH3:7])[n:5]1>>O=[C:3]([C:2]=[CH:1]O)[cH3:4].[N:5][N:6][cH3:7]\"\n      ],\n      \"mapped_reaction_smiles\": [\n        \"[CH3:1][c:2]1[cH:3][cH:4][c:5](-[c:6]2[cH:7][c:8]([C:9]([F:10])([F:11])[F:12])[n:13][n:14]2-[c:15]2[cH:16][cH:17][c:18]([S:19]([NH2:20])(=[O:21])=[O:22])[cH:23][cH:24]2)[cH:25][cH:26]1>>[CH3:1][c:2]1[cH:3][cH:4][c:5]([C:6]([CH:7]=[C:8]([C:9]([F:10])([F:11])[F:12])[OH:27])=[O:28])[cH:25][cH:26]1.[NH2:13][NH:14][c:15]1[cH:16][cH:17][c:18]([S:19]([NH2:20])(=[O:21])=[O:22])[cH:23][cH:24]1\"\n      ],\n      \"precursors\": [\n        {\n          \"smiles\": \"NNc1ccc(S(N)(=O)=O)cc1\",\n          \"in_stock\": true,\n          \"inchikey\": \"NBJSNAGTUCWQRO-UHFFFAOYSA-N\"\n        },\n        {\n          \"smiles\": \"Cc1ccc(C(=O)C=C(O)C(F)(F)F)cc1\",\n          \"in_stock\": true,\n          \"inchikey\": \"SLHAPDLXLHGRKY-UHFFFAOYSA-N\"\n        }\n      ],\n      \"score\": {\n        \"state score\": 0.9976287063411217,\n        \"number of reactions\": 1,\n        \"number of pre-cursors\": 2,\n        \"number of pre-cursors in stock\": 2\n      },\n      \"search_metadata\": {\n        \"created_at_iteration\": 3,\n        \"is_solved\": true\n      },\n      \"template_metadata\": [\n        {\n          \"template_hash\": \"eac91616819ea24cdae1328753e3718288efaad8e55948914af43612138013ab\",\n          \"classification\": \"0.0 Unrecognized\",\n          \"library_occurence\": 24,\n          \"policy_probability\": 0.01759999990463257,\n          \"policy_probability_rank\": 2,\n          \"policy_name\": \"uspto\",\n          \"template_code\": 39024\n        }\n      ]\n    },\n    {\n      \"route_id\": \"AIz-R03\",\n      \"raw_tree_index\": 3,\n      \"retrosynthetic_reaction_smiles\": [\n        \"[cH:1]1[c:3][c:2](-[cH3:4])[n:6](-[cH3:7])[n:5]1>>CCO[CH:1]=O.O=[C:2]([C:3])[cH3:4].[N:5][N:6][cH3:7]\"\n      ],\n      \"mapped_reaction_smiles\": [\n        \"[CH3:1][c:2]1[cH:3][cH:4][c:5](-[c:6]2[cH:7][c:8]([C:9]([F:10])([F:11])[F:12])[n:13][n:14]2-[c:15]2[cH:16][cH:17][c:18]([S:19]([NH2:20])(=[O:21])=[O:22])[cH:23][cH:24]2)[cH:25][cH:26]1>>[C:8]([C:9]([F:10])([F:11])[F:12])([O:27][CH2:28][CH3:29])=[O:30].[CH3:1][c:2]1[cH:3][cH:4][c:5]([C:6]([CH3:7])=[O:31])[cH:25][cH:26]1.[NH2:13][NH:14][c:15]1[cH:16][cH:17][c:18]([S:19]([NH2:20])(=[O:21])=[O:22])[cH:23][cH:24]1\"\n      ],\n      \"precursors\": [\n        {\n          \"smiles\": \"CC(=O)c1ccc(C)cc1\",\n          \"in_stock\": true,\n          \"inchikey\": \"GNKZMNRKLCTJAY-UHFFFAOYSA-N\"\n        },\n        {\n          \"smiles\": \"CCOC(=O)C(F)(F)F\",\n          \"in_stock\": true,\n          \"inchikey\": \"STSCVKRWJPWALQ-UHFFFAOYSA-N\"\n        },\n        {\n          \"smiles\": \"NNc1ccc(S(N)(=O)=O)cc1\",\n          \"in_stock\": true,\n          \"inchikey\": \"NBJSNAGTUCWQRO-UHFFFAOYSA-N\"\n        }\n      ],\n      \"score\": {\n        \"state score\": 0.9976287063411217,\n        \"number of reactions\": 1,\n        \"number of pre-cursors\": 3,\n        \"number of pre-cursors in stock\": 3\n      },\n      \"search_metadata\": {\n        \"created_at_iteration\": 5,\n        \"is_solved\": true\n      },\n      \"template_metadata\": [\n        {\n          \"template_hash\": \"965a67ad999b8bc0db07396f6fc23bcb9db6a28c69b0e1d357a501eb7c02a7b7\",\n          \"classification\": \"0.0 Unrecognized\",\n          \"library_occurence\": 9,\n          \"policy_probability\": 0.007600000128149986,\n          \"policy_probability_rank\": 5,\n          \"policy_name\": \"uspto\",\n          \"template_code\": 25024\n        }\n      ]\n    },\n    {\n      \"route_id\": \"AIz-R04\",\n      \"raw_tree_index\": 4,\n      \"retrosynthetic_reaction_smiles\": [\n        \"[c:1]([cH2:2])([cH2:3])-[n:5](:[NH:4])[cH2:6]>>F[c:1]([cH2:2])[cH2:3].[NH:4]:[n:5][cH2:6]\"\n      ],\n      \"mapped_reaction_smiles\": [\n        \"[CH3:1][c:2]1[cH:3][cH:4][c:5](-[c:6]2[cH:7][c:8]([C:9]([F:10])([F:11])[F:12])[n:13][n:14]2-[c:15]2[cH:16][cH:17][c:18]([S:19]([NH2:20])(=[O:21])=[O:22])[cH:23][cH:24]2)[cH:25][cH:26]1>>[CH3:1][c:2]1[cH:3][cH:4][c:5](-[c:6]2[cH:7][c:8]([C:9]([F:10])([F:11])[F:12])[n:13][nH:14]2)[cH:25][cH:26]1.[c:15]1([F:27])[cH:16][cH:17][c:18]([S:19]([NH2:20])(=[O:21])=[O:22])[cH:23][cH:24]1\"\n      ],\n      \"precursors\": [\n        {\n          \"smiles\": \"NS(=O)(=O)c1ccc(F)cc1\",\n          \"in_stock\": true,\n          \"inchikey\": \"LFLSATHZMYYIAQ-UHFFFAOYSA-N\"\n        },\n        {\n          \"smiles\": \"Cc1ccc(-c2cc(C(F)(F)F)n[nH]2)cc1\",\n          \"in_stock\": true,\n          \"inchikey\": \"NQEFIPVOJGJVRG-UHFFFAOYSA-N\"\n        }\n      ],\n      \"score\": {\n        \"state score\": 0.9976287063411217,\n        \"number of reactions\": 1,\n        \"number of pre-cursors\": 2,\n        \"number of pre-cursors in stock\": 2\n      },\n      \"search_metadata\": {\n        \"created_at_iteration\": 8,\n        \"is_solved\": true\n      },\n      \"template_metadata\": [\n        {\n          \"template_hash\": \"2f0ef296b9d9cf80a850c9573cc44484767076e885537e14a823c052e71bb108\",\n          \"classification\": \"0.0 Unrecognized\",\n          \"library_occurence\": 326,\n          \"policy_probability\": 0.002099999925121665,\n          \"policy_probability_rank\": 10,\n          \"policy_name\": \"uspto\",\n          \"template_code\": 7895\n        }\n      ]\n    },\n    {\n      \"route_id\": \"AIz-R05\",\n      \"raw_tree_index\": 5,\n      \"retrosynthetic_reaction_smiles\": [\n        \"[c:1]([cH2:2])([cH2:3])-[n:5](:[NH:4])[cH2:6]>>Br[c:1]([cH2:2])[cH2:3].[NH:4]:[n:5][cH2:6]\"\n      ],\n      \"mapped_reaction_smiles\": [\n        \"[CH3:1][c:2]1[cH:3][cH:4][c:5](-[c:6]2[cH:7][c:8]([C:9]([F:10])([F:11])[F:12])[n:13][n:14]2-[c:15]2[cH:16][cH:17][c:18]([S:19]([NH2:20])(=[O:21])=[O:22])[cH:23][cH:24]2)[cH:25][cH:26]1>>[CH3:1][c:2]1[cH:3][cH:4][c:5](-[c:6]2[cH:7][c:8]([C:9]([F:10])([F:11])[F:12])[n:13][nH:14]2)[cH:25][cH:26]1.[c:15]1([Br:27])[cH:16][cH:17][c:18]([S:19]([NH2:20])(=[O:21])=[O:22])[cH:23][cH:24]1\"\n      ],\n      \"precursors\": [\n        {\n          \"smiles\": \"Cc1ccc(-c2cc(C(F)(F)F)n[nH]2)cc1\",\n          \"in_stock\": true,\n          \"inchikey\": \"NQEFIPVOJGJVRG-UHFFFAOYSA-N\"\n        },\n        {\n          \"smiles\": \"NS(=O)(=O)c1ccc(Br)cc1\",\n          \"in_stock\": true,\n          \"inchikey\": \"STYQHICBPYRHQK-UHFFFAOYSA-N\"\n        }\n      ],\n      \"score\": {\n        \"state score\": 0.9976287063411217,\n        \"number of reactions\": 1,\n        \"number of pre-cursors\": 2,\n        \"number of pre-cursors in stock\": 2\n      },\n      \"search_metadata\": {\n        \"created_at_iteration\": 9,\n        \"is_solved\": true\n      },\n      \"template_metadata\": [\n        {\n          \"template_hash\": \"6a3936c6d98a7e61c850ef34fc2aaf0d1db53682f7bb35c228a76f980a0e061c\",\n          \"classification\": \"0.0 Unrecognized\",\n          \"library_occurence\": 366,\n          \"policy_probability\": 0.0020000000949949026,\n          \"policy_probability_rank\": 11,\n          \"policy_name\": \"uspto\",\n          \"template_code\": 17708\n        }\n      ]\n    }\n  ],\n  \"selected_route_id\": \"AIz-R01-LITEXP\",\n  \"selection_reason\": \"R01 is a one-step AiZynthFinder pyrazole cyclocondensation disconnection whose 1,3-diketone and hydrazine leaves are both flagged in stock. Unlike R03, it does not collapse the preparation of the diketone and ring closure into one three-precursor template. R01 has a direct literature match at its cyclocondensation; its diketone leaf is expanded by a separately labelled literature step.\",\n  \"selected_route_source_type\": \"AiZynthFinder route with one literature-supported expansion of an AiZynthFinder-stock intermediate; not wholly AI-generated\",\n  \"tautomer_analysis\": {\n    \"R01_keto_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n    \"R02_enol_smiles\": \"Cc1ccc(C(=O)C=C(O)C(F)(F)F)cc1\",\n    \"same_formula\": true,\n    \"same_rdkit_canonical_tautomer\": true,\n    \"formula\": \"C11H9F3O2\",\n    \"interpretation\": \"R01 and R02 differ only by beta-diketone keto/enol tautomer representation; count them as one chemical disconnection family, not independent route diversity.\"\n  },\n  \"route_interpretation\": {\n    \"ai_original_forward_reaction_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n    \"expanded_forward_steps\": [\n      {\n        \"route_id\": \"AIz-R01-LITEXP\",\n        \"step_id\": \"AIZ-R01-S01\",\n        \"source_type\": \"literature_expansion_of_AIz_stock_leaf\",\n        \"reaction_smiles\": \"CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n        \"balanced_equation\": \"CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.CCO\",\n        \"reaction_class\": \"Claisen condensation\",\n        \"reactants\": [\n          \"CC(=O)c1ccc(C)cc1\",\n          \"CCOC(=O)C(F)(F)F\"\n        ],\n        \"product_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n        \"conditions\": {\n          \"base\": \"sodium ethoxide in situ from sodium metal\",\n          \"base_equiv\": 1.4,\n          \"solvent\": \"absolute ethanol\",\n          \"temperature_c\": 25,\n          \"duration_h\": 3,\n          \"equiv\": {\n            \"4-methylacetophenone\": 1.0,\n            \"ethyl trifluoroacetate\": 1.1\n          },\n          \"concentration_m\": 0.71,\n          \"concentration_basis\": \"4-methylacetophenone\"\n        },\n        \"reported_yield\": {\n          \"value_percent\": 100,\n          \"type\": \"isolated\",\n          \"source_id\": \"SR2021\",\n          \"note\": \"author-reported isolated yield; not remeasured or an AI prediction.\"\n        }\n      },\n      {\n        \"route_id\": \"AIz-R01-LITEXP\",\n        \"step_id\": \"AIZ-R01-S02\",\n        \"source_type\": \"AiZynthFinder_R01; independently literature-matched\",\n        \"reaction_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n        \"balanced_equation\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1.O.O.[ClH]\",\n        \"parrot_model_input_reaction_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n        \"reaction_class\": \"pyrazole cyclocondensation\",\n        \"reactants\": [\n          \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n          \"NNc1ccc(S(N)(=O)=O)cc1\",\n          \"[ClH]\"\n        ],\n        \"product_smiles\": \"Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n        \"conditions\": {\n          \"reactant_salt\": \"4-sulfamidophenylhydrazine hydrochloride\",\n          \"equiv\": {\n            \"diketone\": 1.1,\n            \"hydrazine_hydrochloride\": 1.0\n          },\n          \"solvent\": \"absolute ethanol\",\n          \"temperature_c\": 80,\n          \"duration_h\": 17,\n          \"concentration_m\": 0.08,\n          \"concentration_basis\": \"diketone [5]\",\n          \"base\": \"not specified in selected protocol\"\n        },\n        \"reported_yield\": {\n          \"value_percent\": 90,\n          \"type\": \"isolated\",\n          \"source_id\": \"SR2021\",\n          \"note\": \"author-reported step yield; hydrazine hydrochloride basis; not an AI prediction.\"\n        }\n      }\n    ],\n    \"stoichiometric_validation\": {\n      \"target_inchikey_matches\": true,\n      \"step1_atom_balanced_with_ethanol\": true,\n      \"step2_atom_balanced_with_two_waters_and_regenerated_hcl\": true\n    }\n  },\n  \"interpretation_cautions\": [\n    \"AIzynthFinder original R01 contains only the cyclocondensation because its diketone leaf is already in the configured stock.\",\n    \"The expanded first step is taken from the selected paper and is not an AiZynthFinder prediction.\",\n    \"R03 lists 4-methylacetophenone, ethyl trifluoroacetate and hydrazine as three co-precursors in one template. The selected paper reports a separate Claisen condensation and cyclocondensation; treat R03 as a compressed/telescoped-looking model representation, not proof of a one-step reaction.\",\n    \"R04/R05 are alternative aryl-fluoride/aryl-bromide N-arylation disconnections and were not selected because their one-step reaction conditions and regioselective feasibility lack literature validation in the selected baseline.\",\n    \"AiZynthFinder solved/in-stock flags are model-stock classifications, not experimental yield or route validation.\"\n  ],\n  \"literature\": {\n    \"source_id\": \"SR2021\",\n    \"doi\": \"10.1039/D0RE00346H\",\n    \"url\": \"https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h\"\n  }\n}\n"
    },
    {
      "path": "raw/askcos_local/preexisting_limitations/AIZ-R01-S01/limitation.json",
      "sha256": "3cda2de9ce3ed3708153d1dc70100b122793bda0c12f49824fbcc1df3e1f044a",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"stage\": \"conditions\",\n  \"model_id\": \"askcos_context_recommender\",\n  \"route_id\": \"AIz-R01-LITEXP\",\n  \"step_id\": \"AIZ-R01-S01\",\n  \"status\": \"blocked\",\n  \"reason\": \"School ASKCOS endpoint, port, deployed version and authentication method were not provided. Only request JSON was prepared in school_handoff; no ASKCOS model call was made.\",\n  \"created_utc\": \"2026-12-14T06:25:42+00:00\",\n  \"executed\": false\n}\n"
    },
    {
      "path": "raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/provenance.json",
      "sha256": "169b0a0143b6051bff8ed6bf08c1b1ec376550b9d2434717e3caa5270500e853",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"project-condition-import-v1\",\n  \"execution\": {\n    \"format\": \"project-model-execution-v1\",\n    \"model_id\": \"askcos_context_recommender\",\n    \"executed\": true,\n    \"exit_code\": 0,\n    \"source_revision\": \"d3422bf7681d6dd62abec214ac2ddbb319d6031f\",\n    \"checkpoint_identity\": \"ASKCOS Context Recommender v2 FP-small-20191118; 2048-bit Morgan fingerprints, radius 3; official v2 model archive\",\n    \"checkpoint_sha256\": \"128fa5ef4a03f7bae971c1b72be563dfe3c8b7f0636c46a873d7b1d6431e82bc\",\n    \"started_utc\": \"2026-12-14T08:00:15.421069+00:00\",\n    \"finished_utc\": \"2026-12-14T08:00:15.755210+00:00\",\n    \"argv\": [\n      \"POST\",\n      \"http://127.0.0.1:9901/api/v2/condition/FP\",\n      \"--request-file\",\n      \"request_body_AIZ-R01-S01.json\",\n      \"--prepared-input\",\n      \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\inputs\\\\conditions\\\\AIz-R01-LITEXP\\\\AIZ-R01-S01.askcos.json\"\n    ],\n    \"input_sha256\": \"4385ba952fe308f005055c1cb202ee125377a4a1e6836bead62736d09f6945e6\",\n    \"response_sha256\": \"add12d44008a54b940383a4884aba4aeb080432a5e7d18176a7ab8c71d0a401f\",\n    \"device\": \"CPU\",\n    \"duration_seconds\": 0.315,\n    \"http_status\": 200,\n    \"transmitted_request_sha256\": \"02e56dee64de9edb26e7573783f1a3474273915e5e0f3bee1cc7e6f326ce6510\",\n    \"model_directory\": \"C:/OrganicSynthesisWorkspace/models/askcos-v2/v2\",\n    \"python\": \"3.8.17\",\n    \"tensorflow\": \"2.7.4\"\n  },\n  \"source_revision\": \"d3422bf7681d6dd62abec214ac2ddbb319d6031f\",\n  \"request\": {\n    \"step_id\": \"AIZ-R01-S01\",\n    \"reaction_smiles\": \"CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n    \"inputs\": {\n      \"parrot\": {\n        \"path\": \"inputs/conditions/AIz-R01-LITEXP/AIZ-R01-S01.parrot.txt\",\n        \"sha256\": \"175b1246d17592997bb5aba77bb16d6e7cece1e729236e97de6e32008e5c9f70\",\n        \"execution_template_path\": \"inputs/conditions/AIz-R01-LITEXP/AIZ-R01-S01.parrot.execution.template.json\"\n      },\n      \"askcos_context_recommender\": {\n        \"path\": \"inputs/conditions/AIz-R01-LITEXP/AIZ-R01-S01.askcos.json\",\n        \"sha256\": \"4385ba952fe308f005055c1cb202ee125377a4a1e6836bead62736d09f6945e6\",\n        \"execution_template_path\": \"inputs/conditions/AIz-R01-LITEXP/AIZ-R01-S01.askcos_context_recommender.execution.template.json\"\n      }\n    }\n  },\n  \"response_sha256\": \"add12d44008a54b940383a4884aba4aeb080432a5e7d18176a7ab8c71d0a401f\",\n  \"parser_format\": \"askcos-v2-condition\",\n  \"parser_sources\": {\n    \"path\": \"config/model_sources.json\",\n    \"sha256\": \"aa3b69e5f3731632df0dc0e815ab012c6dd073640a73daa1d989d5dbc8d3b68a\",\n    \"verified_on\": \"2026-12-14\",\n    \"model\": {\n      \"model_id\": \"askcos_context_recommender\",\n      \"repository\": \"https://gitlab.com/mlpds_mit/askcosv2/context_recommender\",\n      \"gitlab_project_id\": 46793576,\n      \"inspected_ref\": \"main\",\n      \"inspected_commit\": \"d3422bf7681d6dd62abec214ac2ddbb319d6031f\",\n      \"files\": [\n        {\n          \"path\": \"app/common/schemas/request.py\",\n          \"blob_sha\": \"9a4bdc45189de20704aea9ee9c2a0abe89510bff\",\n          \"purpose\": \"smiles:str; optional reagents:list[str]; n_conditions:int.\"\n        },\n        {\n          \"path\": \"app/common/schemas/condition.py\",\n          \"blob_sha\": \"60b2e18e718fa087ee025d1155ebeda0415d1539\",\n          \"purpose\": \"agents, nullable temperature and score; agent smi_or_name/role/amt; role defaults UNKNOWN; no amount unit field.\"\n        },\n        {\n          \"path\": \"app/common/utils/utils.py\",\n          \"blob_sha\": \"8870a58c9017ddc9d11157a2d9945257a7ac3a10\",\n          \"purpose\": \"Role enumeration serializes uppercase names.\"\n        },\n        {\n          \"path\": \"app/v2/api/endpoints.py\",\n          \"blob_sha\": \"17396d8cb5361b4a4840a06d7b831279b415a916\",\n          \"purpose\": \"condition endpoint converts reactants/reagents dictionaries into agents; omitted reagent roles remain UNKNOWN. predict endpoint returns raw dictionaries.\"\n        },\n        {\n          \"path\": \"app/v2/schemas/conditions.py\",\n          \"blob_sha\": \"a2eac8341638d59448628a3d2073bb7a1df6e5e5\",\n          \"purpose\": \"Raw reactants/reagents dictionaries, temperature, reagents_score.\"\n        },\n        {\n          \"path\": \"app/v2/services/recommender.py\",\n          \"blob_sha\": \"460f481254a39b7ab3c0a63eb5a2ebd43d1780a4\",\n          \"purpose\": \"predict_temperature returns the model value times 273.15; recommend explicitly labels its temperature as Kelvin. Do not infer Celsius from the field name.\"\n        },\n        {\n          \"path\": \"README.md\",\n          \"blob_sha\": \"f615ca0260f324f727661c500bb53c40935787d3\",\n          \"purpose\": \"MIT license declaration; official FP endpoint example and Docker/Singularity deployment instructions.\"\n        },\n        {\n          \"path\": \"Dockerfile\",\n          \"blob_sha\": \"2fa56c55441ac20120e23ed7aad723fd4d1cb908\",\n          \"purpose\": \"Documented CPU service stack: Python 3.8.17, RDKit 2020.09.5 and TensorFlow CPU 2.7.4; Linux container recipe.\"\n        },\n        {\n          \"path\": \"app/v2/api/deps.py\",\n          \"blob_sha\": \"5bc9e58cc7c302c856598055ed3320add343a408\",\n          \"purpose\": \"Default FP model paths and service dependency; get_models eagerly loads FP and GRAPH.\"\n        },\n        {\n          \"path\": \"app/v2/services/config/config.py\",\n          \"blob_sha\": \"d1c54bbba4dc0c187dbf86aefa63dd6a65de066b\",\n          \"purpose\": \"Default FP-small 2048-bit Morgan fingerprint configuration and v2 model paths.\"\n        },\n        {\n          \"path\": \"scripts/download_trained_models.sh\",\n          \"blob_sha\": \"28897abd52d40d3ef99b10a13f5a22ff2e693444\",\n          \"purpose\": \"Official model download script; v1 and v2 Dropbox archives; v2 archive only used for this FP run.\"\n        }\n      ],\n      \"implemented_endpoints\": [\n        \"POST /api/v2/condition/FP\",\n        \"POST /api/v2/predict/FP\"\n      ],\n      \"unsupported_without_separate_mapping\": [\n        \"v1 condition endpoints\",\n        \"API gateway wrappers\",\n        \"other revised output schemas\"\n      ],\n      \"school_execution_tested\": false,\n      \"model_license\": \"MIT (README states models are released under source license)\",\n      \"model_archive\": {\n        \"source\": \"Official scripts/download_trained_models.sh v2.tar.gz URL\",\n        \"expected_size_bytes\": 2233152940,\n        \"downloaded\": true,\n        \"archive_sha256\": \"pending archive completion\"\n      },\n      \"windows_native_support\": \"Not documented; Dockerfile and Singularity recipe are Linux-based. Existing Ubuntu WSL2 used; no new Docker/WSL install.\",\n      \"local_setup_status\": \"IMPORT_VERIFIED; model archive downloading; target inference pending\"\n    },\n    \"note\": \"Inspected adapter-source snapshot; not the installed school code/checkpoint version.\"\n  },\n  \"notes\": {\n    \"raw_candidate_count\": 3,\n    \"temperature_note\": \"Verified v2 implementation returns kelvin; no Celsius conversion applied.\",\n    \"agent_note\": \"Omitted roles remain UNKNOWN. amt is retained without an invented unit.\"\n  }\n}\n"
    },
    {
      "path": "raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/response.json",
      "sha256": "add12d44008a54b940383a4884aba4aeb080432a5e7d18176a7ab8c71d0a401f",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "[{\"agents\":[{\"smi_or_name\":\"CC(=O)c1ccc(C)cc1\",\"role\":\"REACTANT\",\"amt\":1.0},{\"smi_or_name\":\"CCOC(=O)C(F)(F)F\",\"role\":\"REACTANT\",\"amt\":1.2264198064804077},{\"smi_or_name\":\"Cl\",\"amt\":1.8364770412445068},{\"smi_or_name\":\"COC(C)(C)C\",\"amt\":14.041703224182129},{\"smi_or_name\":\"CO[Na]\",\"amt\":1.3506088256835938}],\"temperature\":270.73196086585517,\"score\":0.03480020978320285},{\"agents\":[{\"smi_or_name\":\"CC(=O)c1ccc(C)cc1\",\"role\":\"REACTANT\",\"amt\":1.0},{\"smi_or_name\":\"CCOC(=O)C(F)(F)F\",\"role\":\"REACTANT\",\"amt\":1.215440034866333},{\"smi_or_name\":\"CO\",\"amt\":12.066587448120117},{\"smi_or_name\":\"Cl\",\"amt\":1.2866345643997192},{\"smi_or_name\":\"COC(C)(C)C\",\"amt\":16.897350311279297},{\"smi_or_name\":\"CO[Na]\",\"amt\":1.4082540273666382}],\"temperature\":269.9738682568073,\"score\":0.030121426603923297},{\"agents\":[{\"smi_or_name\":\"CC(=O)c1ccc(C)cc1\",\"role\":\"REACTANT\",\"amt\":1.0},{\"smi_or_name\":\"CCOC(=O)C(F)(F)F\",\"role\":\"REACTANT\",\"amt\":1.2283375263214111},{\"smi_or_name\":\"COC(C)(C)C\",\"amt\":15.605910301208496},{\"smi_or_name\":\"CO[Na]\",\"amt\":1.556790828704834}],\"temperature\":268.1166935920715,\"score\":0.014232483170678153}]"
    },
    {
      "path": "raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S02/provenance.json",
      "sha256": "7b56084338e75a32b925ee86fb4e8543ee540fb60aa3bba2d890658881530d4f",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"project-condition-import-v1\",\n  \"execution\": {\n    \"format\": \"project-model-execution-v1\",\n    \"model_id\": \"askcos_context_recommender\",\n    \"executed\": true,\n    \"exit_code\": 0,\n    \"source_revision\": \"d3422bf7681d6dd62abec214ac2ddbb319d6031f\",\n    \"checkpoint_identity\": \"ASKCOS Context Recommender v2 FP-small-20191118; 2048-bit Morgan fingerprints, radius 3; official v2 model archive\",\n    \"checkpoint_sha256\": \"128fa5ef4a03f7bae971c1b72be563dfe3c8b7f0636c46a873d7b1d6431e82bc\",\n    \"started_utc\": \"2026-12-14T08:00:15.755319+00:00\",\n    \"finished_utc\": \"2026-12-14T08:00:15.980746+00:00\",\n    \"argv\": [\n      \"POST\",\n      \"http://127.0.0.1:9901/api/v2/condition/FP\",\n      \"--request-file\",\n      \"request_body_AIZ-R01-S02.json\",\n      \"--prepared-input\",\n      \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\OrganicSynthesisFinal\\\\runs\\\\celecoxib-20261214-experiment01-askcos-local\\\\inputs\\\\conditions\\\\AIz-R01-LITEXP\\\\AIZ-R01-S02.askcos.json\"\n    ],\n    \"input_sha256\": \"d44a2710632fe23e548a6ad5a706629b79e853ece20a6fc690547b78ac7e0fd3\",\n    \"response_sha256\": \"6e755a450cf119ed7f8d99501e0af9d41936d8ccedb8666510b75ac8918d2f83\",\n    \"device\": \"CPU\",\n    \"duration_seconds\": 0.21,\n    \"http_status\": 200,\n    \"transmitted_request_sha256\": \"1bc0dee088b11baf1855a61d3949f739664e7c4d726fc48dd66d5e8966785aa5\",\n    \"model_directory\": \"C:/OrganicSynthesisWorkspace/models/askcos-v2/v2\",\n    \"python\": \"3.8.17\",\n    \"tensorflow\": \"2.7.4\"\n  },\n  \"source_revision\": \"d3422bf7681d6dd62abec214ac2ddbb319d6031f\",\n  \"request\": {\n    \"step_id\": \"AIZ-R01-S02\",\n    \"reaction_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n    \"inputs\": {\n      \"parrot\": {\n        \"path\": \"inputs/conditions/AIz-R01-LITEXP/AIZ-R01-S02.parrot.txt\",\n        \"sha256\": \"b868080f0d666176b07a9def670bd501d6375747657b0a70c1df01ceea48c800\",\n        \"execution_template_path\": \"inputs/conditions/AIz-R01-LITEXP/AIZ-R01-S02.parrot.execution.template.json\"\n      },\n      \"askcos_context_recommender\": {\n        \"path\": \"inputs/conditions/AIz-R01-LITEXP/AIZ-R01-S02.askcos.json\",\n        \"sha256\": \"d44a2710632fe23e548a6ad5a706629b79e853ece20a6fc690547b78ac7e0fd3\",\n        \"execution_template_path\": \"inputs/conditions/AIz-R01-LITEXP/AIZ-R01-S02.askcos_context_recommender.execution.template.json\"\n      }\n    }\n  },\n  \"response_sha256\": \"6e755a450cf119ed7f8d99501e0af9d41936d8ccedb8666510b75ac8918d2f83\",\n  \"parser_format\": \"askcos-v2-condition\",\n  \"parser_sources\": {\n    \"path\": \"config/model_sources.json\",\n    \"sha256\": \"aa3b69e5f3731632df0dc0e815ab012c6dd073640a73daa1d989d5dbc8d3b68a\",\n    \"verified_on\": \"2026-12-14\",\n    \"model\": {\n      \"model_id\": \"askcos_context_recommender\",\n      \"repository\": \"https://gitlab.com/mlpds_mit/askcosv2/context_recommender\",\n      \"gitlab_project_id\": 46793576,\n      \"inspected_ref\": \"main\",\n      \"inspected_commit\": \"d3422bf7681d6dd62abec214ac2ddbb319d6031f\",\n      \"files\": [\n        {\n          \"path\": \"app/common/schemas/request.py\",\n          \"blob_sha\": \"9a4bdc45189de20704aea9ee9c2a0abe89510bff\",\n          \"purpose\": \"smiles:str; optional reagents:list[str]; n_conditions:int.\"\n        },\n        {\n          \"path\": \"app/common/schemas/condition.py\",\n          \"blob_sha\": \"60b2e18e718fa087ee025d1155ebeda0415d1539\",\n          \"purpose\": \"agents, nullable temperature and score; agent smi_or_name/role/amt; role defaults UNKNOWN; no amount unit field.\"\n        },\n        {\n          \"path\": \"app/common/utils/utils.py\",\n          \"blob_sha\": \"8870a58c9017ddc9d11157a2d9945257a7ac3a10\",\n          \"purpose\": \"Role enumeration serializes uppercase names.\"\n        },\n        {\n          \"path\": \"app/v2/api/endpoints.py\",\n          \"blob_sha\": \"17396d8cb5361b4a4840a06d7b831279b415a916\",\n          \"purpose\": \"condition endpoint converts reactants/reagents dictionaries into agents; omitted reagent roles remain UNKNOWN. predict endpoint returns raw dictionaries.\"\n        },\n        {\n          \"path\": \"app/v2/schemas/conditions.py\",\n          \"blob_sha\": \"a2eac8341638d59448628a3d2073bb7a1df6e5e5\",\n          \"purpose\": \"Raw reactants/reagents dictionaries, temperature, reagents_score.\"\n        },\n        {\n          \"path\": \"app/v2/services/recommender.py\",\n          \"blob_sha\": \"460f481254a39b7ab3c0a63eb5a2ebd43d1780a4\",\n          \"purpose\": \"predict_temperature returns the model value times 273.15; recommend explicitly labels its temperature as Kelvin. Do not infer Celsius from the field name.\"\n        },\n        {\n          \"path\": \"README.md\",\n          \"blob_sha\": \"f615ca0260f324f727661c500bb53c40935787d3\",\n          \"purpose\": \"MIT license declaration; official FP endpoint example and Docker/Singularity deployment instructions.\"\n        },\n        {\n          \"path\": \"Dockerfile\",\n          \"blob_sha\": \"2fa56c55441ac20120e23ed7aad723fd4d1cb908\",\n          \"purpose\": \"Documented CPU service stack: Python 3.8.17, RDKit 2020.09.5 and TensorFlow CPU 2.7.4; Linux container recipe.\"\n        },\n        {\n          \"path\": \"app/v2/api/deps.py\",\n          \"blob_sha\": \"5bc9e58cc7c302c856598055ed3320add343a408\",\n          \"purpose\": \"Default FP model paths and service dependency; get_models eagerly loads FP and GRAPH.\"\n        },\n        {\n          \"path\": \"app/v2/services/config/config.py\",\n          \"blob_sha\": \"d1c54bbba4dc0c187dbf86aefa63dd6a65de066b\",\n          \"purpose\": \"Default FP-small 2048-bit Morgan fingerprint configuration and v2 model paths.\"\n        },\n        {\n          \"path\": \"scripts/download_trained_models.sh\",\n          \"blob_sha\": \"28897abd52d40d3ef99b10a13f5a22ff2e693444\",\n          \"purpose\": \"Official model download script; v1 and v2 Dropbox archives; v2 archive only used for this FP run.\"\n        }\n      ],\n      \"implemented_endpoints\": [\n        \"POST /api/v2/condition/FP\",\n        \"POST /api/v2/predict/FP\"\n      ],\n      \"unsupported_without_separate_mapping\": [\n        \"v1 condition endpoints\",\n        \"API gateway wrappers\",\n        \"other revised output schemas\"\n      ],\n      \"school_execution_tested\": false,\n      \"model_license\": \"MIT (README states models are released under source license)\",\n      \"model_archive\": {\n        \"source\": \"Official scripts/download_trained_models.sh v2.tar.gz URL\",\n        \"expected_size_bytes\": 2233152940,\n        \"downloaded\": true,\n        \"archive_sha256\": \"pending archive completion\"\n      },\n      \"windows_native_support\": \"Not documented; Dockerfile and Singularity recipe are Linux-based. Existing Ubuntu WSL2 used; no new Docker/WSL install.\",\n      \"local_setup_status\": \"IMPORT_VERIFIED; model archive downloading; target inference pending\"\n    },\n    \"note\": \"Inspected adapter-source snapshot; not the installed school code/checkpoint version.\"\n  },\n  \"notes\": {\n    \"raw_candidate_count\": 3,\n    \"temperature_note\": \"Verified v2 implementation returns kelvin; no Celsius conversion applied.\",\n    \"agent_note\": \"Omitted roles remain UNKNOWN. amt is retained without an invented unit.\"\n  }\n}\n"
    },
    {
      "path": "raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S02/response.json",
      "sha256": "6e755a450cf119ed7f8d99501e0af9d41936d8ccedb8666510b75ac8918d2f83",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "[{\"agents\":[{\"smi_or_name\":\"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\"role\":\"REACTANT\",\"amt\":1.0},{\"smi_or_name\":\"NNc1ccc(S(N)(=O)=O)cc1\",\"role\":\"REACTANT\",\"amt\":1.0},{\"smi_or_name\":\"[ClH]\",\"role\":\"REACTANT\",\"amt\":1.1013513803482056},{\"smi_or_name\":\"CCO\",\"amt\":35.12232208251953}],\"temperature\":301.81007832884785,\"score\":0.28865941850984633},{\"agents\":[{\"smi_or_name\":\"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\"role\":\"REACTANT\",\"amt\":1.0},{\"smi_or_name\":\"NNc1ccc(S(N)(=O)=O)cc1\",\"role\":\"REACTANT\",\"amt\":1.0},{\"smi_or_name\":\"[ClH]\",\"role\":\"REACTANT\",\"amt\":1.1154550313949585},{\"smi_or_name\":\"CCO\",\"amt\":26.834928512573242},{\"smi_or_name\":\"CCOC(C)=O\",\"amt\":101.86901092529297}],\"temperature\":299.1054120361805,\"score\":0.03330038195842342},{\"agents\":[{\"smi_or_name\":\"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\"role\":\"REACTANT\",\"amt\":1.0},{\"smi_or_name\":\"NNc1ccc(S(N)(=O)=O)cc1\",\"role\":\"REACTANT\",\"amt\":1.0},{\"smi_or_name\":\"[ClH]\",\"role\":\"REACTANT\",\"amt\":1.0871354341506958},{\"smi_or_name\":\"CCO\",\"amt\":28.606857299804688},{\"smi_or_name\":\"O\",\"amt\":231.06057739257812}],\"temperature\":298.6392867565155,\"score\":0.03227580546155031}]"
    },
    {
      "path": "raw/conditions/parrot/AIz-R01-LITEXP/AIZ-R01-S01/response.csv",
      "sha256": "61250213ec2a963f80ab85d9cd4ba3a6a14540db23885b1adc288e15aa55fb04",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "rxn_smiles,top-k,catalyst1,solvent1,solvent2,reagent1,reagent2,scores\nCC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1,top-1,,CCOCC,,Cl,C[O-].[Na+],-2.2676\n,top-2,,COC(C)(C)C,,Cl,C[O-].[Na+],-2.5014\n,top-3,,C1CCOC1,,[H-].[Na+],,-2.9515\n,top-4,,C1CCOC1,,Cl,[H-].[Na+],-3.621\n,top-5,,CCOCC,,CO,C[O-].[Na+],-3.6961\n,top-6,,CCOCC,,C[O-].[Na+],,-3.7533\n,top-7,,COC(C)(C)C,,CC(C)(C)[O-].[K+],,-3.781\n,top-8,,COC(C)(C)C,,C[O-].[Na+],,-3.8642\n,top-9,,C1CCOC1,,CC(C)(C)[O-].[K+],,-4.4889\n,top-10,CO,CCOCC,,C[O-].[Na+],,-9.1402\n,top-11,CO,,,C[O-].[Na+],,-9.1738\n,top-12,CO,C1CCOC1,,C[O-].[Na+],,-10.3691\n,top-13,CO,C1CCOC1,,[H-].[Na+],,-10.3698\n,top-14,CO,C1CCOC1,,Cl,C[O-].[Na+],-10.6418\n,top-15,CO,CCOCC,,Cl,C[O-].[Na+],-11.197\n"
    },
    {
      "path": "raw/conditions/parrot/AIz-R01-LITEXP/AIZ-R01-S02/response.csv",
      "sha256": "0aa83b91bf93582114421553a84cc120f0702f7a1f11c8507874a895717a86b5",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "rxn_smiles,top-k,catalyst1,solvent1,solvent2,reagent1,reagent2,scores\nCc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.Cl.NNc1ccc(S(N)(=O)=O)cc1>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1,top-1,,CCO,,,,-1.2558\n,top-2,,CCO,,Cl,,-2.1196\n,top-3,,CO,,,,-2.5905\n,top-4,,CCO,,O,,-3.2167\n,top-5,,CO,,Cl,,-3.2833\n,top-6,,CC(=O)O,,,,-4.041\n,top-7,,CO,,O,,-4.235\n,top-8,Cl,CCO,,,,-5.5813\n,top-9,,CC(=O)O,,O,,-5.9944\n,top-10,,CC(=O)O,,Cl,,-6.2031\n,top-11,Cl,CO,,,,-7.4827\n,top-12,Cl,CCO,,O,,-7.5218\n,top-13,Cl,CCO,,O=C([O-])O.[Na+],,-9.1382\n,top-14,Cl,C1COCCO1,,,,-9.8158\n,top-15,Cl,CO,,O,,-10.0444\n"
    },
    {
      "path": "raw/drfp/experiment01.json",
      "sha256": "1e29361870931b6cbe6ca6a2aabac251b38020ca41a43b066dc67fc74f3cc609",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"status\": \"PARTIAL\",\n  \"drfp_version\": \"0.3.7\",\n  \"python\": \"3.11.18\",\n  \"numpy\": \"2.4.6\",\n  \"rdkit\": \"2026.09.3\",\n  \"xgboost\": \"3.2.0\",\n  \"records\": [\n    {\n      \"step_id\": \"AIZ-R01-S01\",\n      \"fingerprint_path\": \"raw/drfp/AIZ-R01-S01.2048bit.json\",\n      \"nonzero_bits\": 42,\n      \"regressor_available\": \"buchwald-hartwig-xgb-model.json\",\n      \"regressor_training_domain\": \"Buchwald-Hartwig HTE only\",\n      \"regressor_applicability\": \"out_of_domain\",\n      \"yield_prediction_adopted\": false,\n      \"reason\": \"DRFP fingerprint generation is verified; the only existing XGBoost checkpoint is explicitly Buchwald-Hartwig domain and these steps are Claisen acylation/cyclocondensation.\"\n    },\n    {\n      \"step_id\": \"AIZ-R01-S02\",\n      \"fingerprint_path\": \"raw/drfp/AIZ-R01-S02.2048bit.json\",\n      \"nonzero_bits\": 68,\n      \"regressor_available\": \"buchwald-hartwig-xgb-model.json\",\n      \"regressor_training_domain\": \"Buchwald-Hartwig HTE only\",\n      \"regressor_applicability\": \"out_of_domain\",\n      \"yield_prediction_adopted\": false,\n      \"reason\": \"DRFP fingerprint generation is verified; the only existing XGBoost checkpoint is explicitly Buchwald-Hartwig domain and these steps are Claisen acylation/cyclocondensation.\"\n    }\n  ]\n}\n"
    },
    {
      "path": "raw/literature/a05b8787bf0bb1b744287434083ffb92a5e9345a87fb6237ed528726c8949d20.json",
      "sha256": "1ef498751e1de271ef5998360e2bd9a6b347022f3b2a0692ed1dbc1fd5ee182d",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"schema_version\": 1,\n  \"target_id\": \"celecoxib\",\n  \"evidence_type\": \"literature\",\n  \"status\": \"verified_reference_only\",\n  \"ai_inference_executed\": false,\n  \"checked_on\": \"2026-12-05\",\n  \"route_id\": \"LIT-SR2021-BATCH\",\n  \"route_mode\": \"batch\",\n  \"scope\": \"두 주요 반응 단계. 4-sulfamidophenylhydrazine hydrochloride는 투입물로 취급하며 그 전구체 제조는 이 경로의 수율에 합산하지 않는다.\",\n  \"source\": {\n    \"source_id\": \"SR2021\",\n    \"authors\": [\"Chantal Scholtz\", \"Darren L. Riley\"],\n    \"title\": \"Improved batch and flow syntheses of the nonsteroidal anti-inflammatory COX-2 inhibitor celecoxib\",\n    \"journal\": \"Reaction Chemistry & Engineering\",\n    \"year\": 2021,\n    \"volume\": 6,\n    \"pages\": \"138-146\",\n    \"doi\": \"10.1039/D0RE00346H\",\n    \"url\": \"https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h\",\n    \"landing_url\": \"https://pubs.rsc.org/en/content/articlelanding/2021/re/d0re00346h/unauth\",\n    \"access_method\": \"publisher full text retrieved through indexed search; publisher landing page opened\",\n    \"supplementary_information_url\": \"https://www.rsc.org/suppdata/d0/re/d0re00346h/d0re00346h1.pdf\",\n    \"supplementary_information_status\": \"link_verified_content_not_retrieved\"\n  },\n  \"steps\": [\n    {\n      \"step_id\": \"LIT-SR2021-BATCH-S1\",\n      \"evidence_type\": \"literature\",\n      \"route_mode\": \"batch\",\n      \"reaction_class\": \"Claisen condensation\",\n      \"reactants\": [\n        {\"name\": \"4-methylacetophenone\", \"paper_label\": \"3\", \"equivalents\": 1.0},\n        {\"name\": \"ethyl trifluoroacetate\", \"paper_label\": \"4\", \"equivalents\": 1.1}\n      ],\n      \"product\": {\"name\": \"4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione\", \"paper_label\": \"5\"},\n      \"stoichiometry_basis\": \"4-methylacetophenone\",\n      \"base\": {\"name\": \"sodium ethoxide\", \"equivalents\": 1.4, \"preparation_in_source\": \"Na/absolute EtOH; in situ\"},\n      \"additional_catalyst\": null,\n      \"additional_catalyst_status\": \"not_specified_in_selected_protocol\",\n      \"reaction_solvents\": [\"absolute ethanol\"],\n      \"temperature_c\": 25,\n      \"temperature_note\": \"Discussion: 25 °C; experimental procedure: room temperature.\",\n      \"reaction_duration_h\": 3,\n      \"duration_scope\": \"reaction_hold_excludes_addition_and_workup\",\n      \"concentration_m\": 0.71,\n      \"concentration_basis\": \"4-methylacetophenone; Table 2 entry 2\",\n      \"pressure\": null,\n      \"pressure_status\": \"not_specified_in_selected_protocol\",\n      \"workup_solvents\": [\"hexane\"],\n      \"workup_summary_ko\": \"반응 용매 제거 후 hexane 처리·여과로 회수.\",\n      \"yield_percent\": 100,\n      \"yield_type\": \"isolated\",\n      \"yield_scope\": \"step\",\n      \"yield_status\": \"reported_by_authors_not_remeasured\",\n      \"yield_note\": \"논문의 보고값을 보존한다. 정량적 회수의 보고이며 AI 예측값·재현 보장·순도 100%라는 뜻은 아니다.\",\n      \"source_id\": \"SR2021\",\n      \"source_url\": \"https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h\",\n      \"source_doi\": \"10.1039/D0RE00346H\",\n      \"source_locators\": [\n        \"Results and discussion > Batch optimization of stage 1 > Table 2, entry 2 and final paragraph\",\n        \"Experimental section > Batch syntheses > compound [5]\"\n      ],\n      \"next_step_ids\": [\"LIT-SR2021-BATCH-S2\"]\n    },\n    {\n      \"step_id\": \"LIT-SR2021-BATCH-S2\",\n      \"evidence_type\": \"literature\",\n      \"route_mode\": \"batch\",\n      \"reaction_class\": \"Cyclocondensation to pyrazole\",\n      \"reactants\": [\n        {\"name\": \"4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione\", \"paper_label\": \"5\", \"equivalents\": 1.1},\n        {\"name\": \"4-sulfamidophenylhydrazine hydrochloride\", \"paper_label\": \"6\", \"equivalents\": 1.0}\n      ],\n      \"product\": {\"name\": \"celecoxib\", \"paper_label\": \"1\"},\n      \"stoichiometry_basis\": \"4-sulfamidophenylhydrazine hydrochloride\",\n      \"base\": null,\n      \"base_status\": \"not_specified_in_selected_protocol\",\n      \"additional_catalyst\": null,\n      \"additional_catalyst_status\": \"not_specified_in_selected_protocol\",\n      \"reaction_solvents\": [\"absolute ethanol\"],\n      \"temperature_c\": 80,\n      \"temperature_note\": \"Selected optimized batch protocol.\",\n      \"reaction_duration_h\": 17,\n      \"duration_scope\": \"reaction_hold_excludes_workup\",\n      \"concentration_m\": 0.08,\n      \"concentration_basis\": \"dione [5]; selected batch discussion paragraph\",\n      \"pressure\": null,\n      \"pressure_status\": \"not_specified_in_selected_protocol\",\n      \"workup_solvents\": [\"ethyl acetate\"],\n      \"workup_summary_ko\": \"반응 용매 제거 후 ethyl acetate 처리·여과, 여액 농축으로 회수.\",\n      \"yield_percent\": 90,\n      \"yield_type\": \"isolated\",\n      \"yield_scope\": \"step\",\n      \"yield_status\": \"reported_by_authors_not_remeasured\",\n      \"yield_note\": \"수율은 hydrazine hydrochloride 투입물 기준의 단계별 보고값이다. HCl 염을 자유 염기와 혼동하지 않는다.\",\n      \"source_id\": \"SR2021\",\n      \"source_url\": \"https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h\",\n      \"source_doi\": \"10.1039/D0RE00346H\",\n      \"source_locators\": [\n        \"Results and discussion > Batch optimization of stage 2 > final paragraph\",\n        \"Experimental section > Batch syntheses > Celecoxib [1]\"\n      ],\n      \"next_step_ids\": []\n    }\n  ],\n  \"reported_route_summary\": {\n    \"evidence_type\": \"literature\",\n    \"yield_percent\": 90,\n    \"yield_scope\": \"authors_batch_process_summary\",\n    \"yield_type\": \"isolated\",\n    \"total_reaction_duration_h\": 20,\n    \"source_locator\": \"Conclusion > first paragraph\",\n    \"calculated_from_steps\": false,\n    \"note\": \"논문 자체의 batch 공정 요약이다. 이 프로젝트의 총수율 계산값이 아니며 개별 단계 수율을 다시 곱하지 않는다.\"\n  },\n  \"source_cautions\": [\n    \"Fig. 4/5의 반응물 번호 표기가 본문 및 실험부와 일치하지 않는다. S2의 물질·당량은 본문 최종 조건과 Celecoxib [1] 실험부를 따른다.\",\n    \"논문의 flow 수율·체류시간·혼합용매는 이 batch 경로에 포함하지 않았다.\",\n    \"실험부의 반올림된 질량·mmol로 100% 보고값을 재계산하여 바꾸지 않았다.\",\n    \"반응 시간은 첨가·후처리·분석을 포함한 전체 실험 소요 시간이 아니다.\"\n  ],\n  \"not_available\": [\n    \"본 프로젝트의 실제 모델 예측값 및 예측 정확도\",\n    \"반복실험 분산 또는 이 두 단계 수율의 예측구간\",\n    \"모든 stock DB에서의 원료 구매 가능 여부\",\n    \"보충정보 PDF 본문 재검증\"\n  ]\n}\n"
    },
    {
      "path": "raw/parrot/AIZ-R01-S01.summary.json",
      "sha256": "cfa8e02905e37f00e626df5103baf7038fce4c4df582732294062590054e582b",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"route_id\": \"AIz-R01-LITEXP\",\n  \"step_id\": \"AIZ-R01-S01\",\n  \"model\": \"Parrot\",\n  \"model_version\": \"0fb2325567e21011589641544e32427c8244e2a9\",\n  \"checkpoint\": \"Parrot_train_in_USPTO_Condition_enhance\",\n  \"checkpoint_sha256\": \"f226fcea2f9bbb510e9a2053991f50374fd3a2427391bdc0b4c7e0b59974f816\",\n  \"dataset\": \"USPTO condition corpus; inference label index loaded\",\n  \"device\": \"CPU\",\n  \"input_reaction_smiles\": \"CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n  \"source_csv\": \"raw/parrot/AIZ-R01-S01.official.csv\",\n  \"top3_csv\": \"raw/parrot/AIZ-R01-S01.top3.csv\",\n  \"temperature_prediction\": null,\n  \"temperature_reason\": \"inference config use_temperature=false (USPTO); no Reaxys model used\",\n  \"raw_candidate_count\": 15,\n  \"command_exit_code\": 0\n}\n"
    },
    {
      "path": "raw/synthex_auto_20261214-144703/manifest.json",
      "sha256": "e7b5e5f7cdaf312f8ae4ff13c6e0a69aec103ca00326a8778d0fd7037595f8bb",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format_version\": \"run-manifest-1.0\",\n  \"run_id\": \"d37165ed6031ed3d\",\n  \"target\": \"CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F\",\n  \"target_id\": \"celecoxib\",\n  \"constraint\": null,\n  \"input_sha256\": \"d385ff63cef5d879ed8e7ce1713fb6c04da4b878d79a75ff35b062d576a3e25c\",\n  \"config\": {\n    \"format_version\": \"synthex-config-1.0\",\n    \"profile\": \"manuscript\",\n    \"llm\": {\n      \"provider\": \"gemini\",\n      \"model\": \"gemini-3.5-flash-lite\",\n      \"use_vertex_ai\": false,\n      \"timeout_seconds\": 90.0,\n      \"max_attempts\": 1,\n      \"max_output_tokens\": 768,\n      \"max_api_calls\": 20,\n      \"max_total_tokens\": 60000,\n      \"thinking_level\": \"minimal\"\n    },\n    \"agents\": {\n      \"strategy_count\": 1,\n      \"route_step_limit\": 3,\n      \"route_proposal_attempts\": 2,\n      \"edit_iteration_limit\": 1,\n      \"editor_turn_limit\": 5,\n      \"strategy_temperature\": 0.1,\n      \"route_temperature\": 0.1,\n      \"critic_temperature\": 0.1,\n      \"editor_temperature\": 0.1,\n      \"analyst_temperature\": 0.1,\n      \"strategy_thinking_level\": \"minimal\",\n      \"route_thinking_level\": \"minimal\",\n      \"critic_thinking_level\": \"minimal\",\n      \"editor_thinking_level\": \"minimal\",\n      \"analyst_thinking_level\": \"minimal\"\n    },\n    \"completion\": {\n      \"enabled\": true,\n      \"aizynthfinder_config\": \"C:\\\\OrganicSynthesisWorkspace\\\\models\\\\aizynth-data\\\\config.yml\",\n      \"stocks\": null,\n      \"expansion_policies\": null,\n      \"filter_policies\": null,\n      \"budget\": {\n        \"max_transforms\": 3,\n        \"iteration_limit\": 20,\n        \"time_limit\": 60,\n        \"return_first\": true\n      }\n    },\n    \"external_asset_manifest\": null\n  },\n  \"config_sha256\": \"45f84679296321be52e1dc8d50e4f587d4e1f58364bba22000097f1efb48d5bd\",\n  \"code_revision\": \"e4ff392ef0e9bdd58799922444901d6e76e5e6fd+dirty\",\n  \"dependency_versions\": {\n    \"synthex\": \"0.1.0\",\n    \"aizynthfinder\": \"4.4.1\",\n    \"google-genai\": \"1.75.0\",\n    \"pydantic\": \"2.14.4\",\n    \"rdkit\": \"2023.9.6\"\n  },\n  \"dependency_lock_sha256\": \"73279d5062067ab4c36eeb665882128fac1351a0a43bba3b3accfc53c5d4fc3f\",\n  \"provider\": \"gemini\",\n  \"model\": \"gemini-3.5-flash-lite\",\n  \"prompt_versions\": {\n    \"strategy_generator\": \"strategy-generator-v2-supported-ops\",\n    \"route_builder\": \"route-builder-reactionjson-v3-aromatic-safety\",\n    \"critic\": \"critic-v2-atom-accounting\",\n    \"editor\": \"editor-v1\",\n    \"analyst\": \"analyst-v1\"\n  },\n  \"prompt_sha256\": {\n    \"strategy_generator\": \"652baab0c2307ef061d103c1753d9a37fd329bb9e1cac0df62bf2c874a42e49c\",\n    \"route_builder\": \"9df1f9633b484ecaa317652ff73ada8cb4e5c5724f6c3720d6274ab3e20763aa\",\n    \"critic\": \"7a22d3f990d6973926d4daf6f0bffed06197a1c5ac72025c9ebd728c83513f9d\",\n    \"editor\": \"071f9055b023b0f2443f59d36ada60819841e923f1102a7710675059ed28b023\",\n    \"analyst\": \"66287e23f36fa03d13839cbd0a81046fb820f6772321a0105b141e0e03ea6d5d\"\n  },\n  \"external_assets\": {\n    \"aizynthfinder_config\": \"76820e46dfaf6c393854bd0634dd2e2be71b9ce515248287aa0ed5959c4f3ba0\"\n  },\n  \"stage_configs\": {\n    \"strategies\": {\n      \"format_version\": \"synthex-config-1.0\",\n      \"profile\": \"manuscript\",\n      \"llm\": {\n        \"provider\": \"gemini\",\n        \"model\": \"gemini-3.5-flash-lite\",\n        \"use_vertex_ai\": false,\n        \"timeout_seconds\": 90.0,\n        \"max_attempts\": 1,\n        \"max_output_tokens\": 768,\n        \"max_api_calls\": 20,\n        \"max_total_tokens\": 60000,\n        \"thinking_level\": \"minimal\"\n      },\n      \"agents\": {\n        \"strategy_count\": 1,\n        \"route_step_limit\": 3,\n        \"route_proposal_attempts\": 2,\n        \"edit_iteration_limit\": 1,\n        \"editor_turn_limit\": 5,\n        \"strategy_temperature\": 0.1,\n        \"route_temperature\": 0.1,\n        \"critic_temperature\": 0.1,\n        \"editor_temperature\": 0.1,\n        \"analyst_temperature\": 0.1,\n        \"strategy_thinking_level\": \"minimal\",\n        \"route_thinking_level\": \"minimal\",\n        \"critic_thinking_level\": \"minimal\",\n        \"editor_thinking_level\": \"minimal\",\n        \"analyst_thinking_level\": \"minimal\"\n      },\n      \"completion\": {\n        \"enabled\": true,\n        \"aizynthfinder_config\": \"C:\\\\OrganicSynthesisWorkspace\\\\models\\\\aizynth-data\\\\config.yml\",\n        \"stocks\": null,\n        \"expansion_policies\": null,\n        \"filter_policies\": null,\n        \"budget\": {\n          \"max_transforms\": 3,\n          \"iteration_limit\": 20,\n          \"time_limit\": 60,\n          \"return_first\": true\n        }\n      },\n      \"external_asset_manifest\": null\n    },\n    \"routes\": {\n      \"format_version\": \"synthex-config-1.0\",\n      \"profile\": \"manuscript\",\n      \"llm\": {\n        \"provider\": \"gemini\",\n        \"model\": \"gemini-3.5-flash-lite\",\n        \"use_vertex_ai\": false,\n        \"timeout_seconds\": 90.0,\n        \"max_attempts\": 1,\n        \"max_output_tokens\": 768,\n        \"max_api_calls\": 20,\n        \"max_total_tokens\": 60000,\n        \"thinking_level\": \"minimal\"\n      },\n      \"agents\": {\n        \"strategy_count\": 1,\n        \"route_step_limit\": 3,\n        \"route_proposal_attempts\": 2,\n        \"edit_iteration_limit\": 1,\n        \"editor_turn_limit\": 5,\n        \"strategy_temperature\": 0.1,\n        \"route_temperature\": 0.1,\n        \"critic_temperature\": 0.1,\n        \"editor_temperature\": 0.1,\n        \"analyst_temperature\": 0.1,\n        \"strategy_thinking_level\": \"minimal\",\n        \"route_thinking_level\": \"minimal\",\n        \"critic_thinking_level\": \"minimal\",\n        \"editor_thinking_level\": \"minimal\",\n        \"analyst_thinking_level\": \"minimal\"\n      },\n      \"completion\": {\n        \"enabled\": true,\n        \"aizynthfinder_config\": \"C:\\\\OrganicSynthesisWorkspace\\\\models\\\\aizynth-data\\\\config.yml\",\n        \"stocks\": null,\n        \"expansion_policies\": null,\n        \"filter_policies\": null,\n        \"budget\": {\n          \"max_transforms\": 3,\n          \"iteration_limit\": 20,\n          \"time_limit\": 60,\n          \"return_first\": true\n        }\n      },\n      \"external_asset_manifest\": null\n    },\n    \"reviewed_routes\": {\n      \"format_version\": \"synthex-config-1.0\",\n      \"profile\": \"manuscript\",\n      \"llm\": {\n        \"provider\": \"gemini\",\n        \"model\": \"gemini-3.5-flash-lite\",\n        \"use_vertex_ai\": false,\n        \"timeout_seconds\": 90.0,\n        \"max_attempts\": 1,\n        \"max_output_tokens\": 768,\n        \"max_api_calls\": 20,\n        \"max_total_tokens\": 60000,\n        \"thinking_level\": \"minimal\"\n      },\n      \"agents\": {\n        \"strategy_count\": 1,\n        \"route_step_limit\": 3,\n        \"route_proposal_attempts\": 2,\n        \"edit_iteration_limit\": 1,\n        \"editor_turn_limit\": 5,\n        \"strategy_temperature\": 0.1,\n        \"route_temperature\": 0.1,\n        \"critic_temperature\": 0.1,\n        \"editor_temperature\": 0.1,\n        \"analyst_temperature\": 0.1,\n        \"strategy_thinking_level\": \"minimal\",\n        \"route_thinking_level\": \"minimal\",\n        \"critic_thinking_level\": \"minimal\",\n        \"editor_thinking_level\": \"minimal\",\n        \"analyst_thinking_level\": \"minimal\"\n      },\n      \"completion\": {\n        \"enabled\": true,\n        \"aizynthfinder_config\": \"C:\\\\OrganicSynthesisWorkspace\\\\models\\\\aizynth-data\\\\config.yml\",\n        \"stocks\": null,\n        \"expansion_policies\": null,\n        \"filter_policies\": null,\n        \"budget\": {\n          \"max_transforms\": 3,\n          \"iteration_limit\": 20,\n          \"time_limit\": 60,\n          \"return_first\": true\n        }\n      },\n      \"external_asset_manifest\": null\n    },\n    \"stitched_routes\": {\n      \"format_version\": \"synthex-config-1.0\",\n      \"profile\": \"manuscript\",\n      \"llm\": {\n        \"provider\": \"gemini\",\n        \"model\": \"gemini-3.5-flash-lite\",\n        \"use_vertex_ai\": false,\n        \"timeout_seconds\": 90.0,\n        \"max_attempts\": 1,\n        \"max_output_tokens\": 768,\n        \"max_api_calls\": 20,\n        \"max_total_tokens\": 60000,\n        \"thinking_level\": \"minimal\"\n      },\n      \"agents\": {\n        \"strategy_count\": 1,\n        \"route_step_limit\": 3,\n        \"route_proposal_attempts\": 2,\n        \"edit_iteration_limit\": 1,\n        \"editor_turn_limit\": 5,\n        \"strategy_temperature\": 0.1,\n        \"route_temperature\": 0.1,\n        \"critic_temperature\": 0.1,\n        \"editor_temperature\": 0.1,\n        \"analyst_temperature\": 0.1,\n        \"strategy_thinking_level\": \"minimal\",\n        \"route_thinking_level\": \"minimal\",\n        \"critic_thinking_level\": \"minimal\",\n        \"editor_thinking_level\": \"minimal\",\n        \"analyst_thinking_level\": \"minimal\"\n      },\n      \"completion\": {\n        \"enabled\": true,\n        \"aizynthfinder_config\": \"C:\\\\OrganicSynthesisWorkspace\\\\models\\\\aizynth-data\\\\config.yml\",\n        \"stocks\": null,\n        \"expansion_policies\": null,\n        \"filter_policies\": null,\n        \"budget\": {\n          \"max_transforms\": 3,\n          \"iteration_limit\": 20,\n          \"time_limit\": 60,\n          \"return_first\": true\n        }\n      },\n      \"external_asset_manifest\": null\n    }\n  },\n  \"stage_config_sha256\": {\n    \"strategies\": \"45f84679296321be52e1dc8d50e4f587d4e1f58364bba22000097f1efb48d5bd\",\n    \"routes\": \"45f84679296321be52e1dc8d50e4f587d4e1f58364bba22000097f1efb48d5bd\",\n    \"reviewed_routes\": \"45f84679296321be52e1dc8d50e4f587d4e1f58364bba22000097f1efb48d5bd\",\n    \"stitched_routes\": \"45f84679296321be52e1dc8d50e4f587d4e1f58364bba22000097f1efb48d5bd\"\n  },\n  \"llm_usage\": {\n    \"calls\": 11,\n    \"input_tokens\": 37015,\n    \"cached_input_tokens\": 2029,\n    \"output_tokens\": 4263,\n    \"thought_tokens\": 0,\n    \"total_tokens\": 41278\n  },\n  \"stage_durations_seconds\": {\n    \"strategies\": 3.965578,\n    \"routes\": 8.726128,\n    \"reviewed_routes\": 2.489848,\n    \"analyses\": 7.050067,\n    \"stitched_routes\": 0.029404\n  },\n  \"status\": \"partial\",\n  \"current_stage\": \"stitched_routes\",\n  \"completed_stages\": [\n    \"strategies\",\n    \"routes\",\n    \"reviewed_routes\",\n    \"stitched_routes\"\n  ],\n  \"artifacts\": {\n    \"strategies\": {\n      \"path\": \"strategies.json\",\n      \"sha256\": \"4e82050e15172d92f8daad1e469774347cb94d809ac22901feea3223b4137092\",\n      \"parent_sha256\": null\n    },\n    \"routes\": {\n      \"path\": \"routes.json\",\n      \"sha256\": \"edf1d761615745f35844899310cba7a98bbc7abc40f1867805464a124c559170\",\n      \"parent_sha256\": \"4e82050e15172d92f8daad1e469774347cb94d809ac22901feea3223b4137092\"\n    },\n    \"reviewed_routes\": {\n      \"path\": \"reviewed_routes.json\",\n      \"sha256\": \"6c28b152cd4d3f933459f2dba82e608ae22b220c0883b8a1c0014833f50963dc\",\n      \"parent_sha256\": \"edf1d761615745f35844899310cba7a98bbc7abc40f1867805464a124c559170\"\n    },\n    \"stitched_routes\": {\n      \"path\": \"stitched_routes.json\",\n      \"sha256\": \"e4df5dfcb9d0b7d06dcf0d14294b2283fb05450a2d709825c2000ebc7642c2db\",\n      \"parent_sha256\": \"6c28b152cd4d3f933459f2dba82e608ae22b220c0883b8a1c0014833f50963dc\"\n    }\n  },\n  \"failure\": null,\n  \"created_at\": \"2026-12-14T05:47:31.204722+00:00\",\n  \"updated_at\": \"2026-12-14T05:49:22.359830+00:00\"\n}\n"
    },
    {
      "path": "raw/synthex_auto_20261214-144703/reviewed_routes.json",
      "sha256": "6c28b152cd4d3f933459f2dba82e608ae22b220c0883b8a1c0014833f50963dc",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "[\n  {\n    \"final_critique\": {\n      \"balance_check\": \"Step S1: MISSING: 1x N, 2x O, 1x S. SURPLUS: none. This is chemically justified as the reverse of sulfonamide installation (e.g., chlorosulfonation followed by ammonolysis). \\nStep S2: MISSING: 6x C. SURPLUS: none. This is chemically justified as the disconnection of the N-aryl bond, where the precursor lacks the aryl ring that is introduced via N-arylation (cross-coupling). \\nPASS\",\n      \"is_satisfactory\": true,\n      \"overall_feedback\": \"The proposed synthetic route is concise, chemically feasible, and relies on standard disconnections (sulfonamide cleavage and N-aryl pyrazole cross-coupling disconnection). All transformations are well-supported by standard organic methodology.\",\n      \"problematic_steps\": []\n    },\n    \"iterations\": [],\n    \"route\": {\n      \"format_version\": \"routejson-1.0\",\n      \"metadata\": {},\n      \"steps\": [\n        {\n          \"conditions\": \"acidic, protic solvent, ambient temperature\",\n          \"description\": \"Removal of the arylsulfonamide substituent via sulfonamide cleavage\",\n          \"id\": \"S1\",\n          \"kind\": \"supporting\",\n          \"metadata\": {},\n          \"operations\": [\n            {\n              \"map_idx\": 16,\n              \"map_root_idx\": 19,\n              \"op\": \"remove_group\"\n            }\n          ],\n          \"rationale\": \"Deconstruct the peripheral benzenesulfonamide group to simplify the synthetic precursor while leaving the core intact.\"\n        },\n        {\n          \"conditions\": \"transition-metal, basic, polar aprotic solvent, high temperature, inert atmosphere\",\n          \"description\": \"Disconnection of the N-aryl bond on the pyrazole ring via a cross-coupling disconnection\",\n          \"id\": \"S2\",\n          \"kind\": \"key\",\n          \"metadata\": {},\n          \"operations\": [\n            {\n              \"map_idx\": 12,\n              \"map_root_idx\": 13,\n              \"op\": \"remove_group\"\n            }\n          ],\n          \"rationale\": \"Disconnecting the N-aryl substituent on the pyrazole nitrogen allows the pyrazole core to be formed separately from a hydrazine and a dicarbonyl, with the aryl group introduced via N-arylation.\"\n        }\n      ],\n      \"target\": \"[CH3:1][c:2]1[cH:3][cH:4][c:5](-[c:8]2[cH:9][c:10]([C:23]([F:24])([F:25])[F:26])[n:11][n:12]2-[c:13]2[cH:14][cH:15][c:16]([S:19](=[O:20])(=[O:21])[NH2:22])[cH:17][cH:18]2)[cH:6][cH:7]1\"\n    },\n    \"status\": \"ok\",\n    \"strategy\": \"Forming the pyrazole core ring via condensation reaction between a substituted hydrazine and a 1,3-dicarbonyl equivalent.\"\n  }\n]\n"
    },
    {
      "path": "raw/yields/drfp_regressor/AIz-R01-LITEXP/AIZ-R01-S01/review.json",
      "sha256": "ac5c07cbf243d8f026704534aba71abf9c7b9c74bebbd89d187465be81caac4c",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"project-yield-review-v1\",\n  \"route_id\": \"AIz-R01-LITEXP\",\n  \"step_id\": \"AIZ-R01-S01\",\n  \"reaction_smiles\": \"CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n  \"model_id\": \"drfp_regressor\",\n  \"applicability\": \"out_of_domain\",\n  \"reaction_family\": \"Claisen acylation / beta-diketone formation\",\n  \"training_reaction_family\": \"Buchwald-Hartwig HTE C-N coupling only\",\n  \"training_substrate_scope\": \"Buchwald-Hartwig HTE substrate panel\",\n  \"training_condition_scope\": \"HTE Buchwald-Hartwig condition panel; not these reaction conditions\",\n  \"checkpoint_identity\": \"repositories/drfp/models/buchwald-hartwig-xgb-model.json\",\n  \"checkpoint_sha256\": null,\n  \"training_sources\": [\n    \"https://github.com/rxn4chemistry/rxn_yields\",\n    \"https://github.com/reymond-group/drfp\"\n  ],\n  \"assessment\": {\n    \"reaction_family_match\": false,\n    \"substrate_scope_match\": false,\n    \"condition_scope_match\": false\n  },\n  \"reason\": \"The only existing DRFP XGBoost regressor is trained for Buchwald-Hartwig HTE C-N coupling. Claisen acylation and pyrazole cyclocondensation are outside that explicitly specialized reaction family. DRFP fingerprints were generated, but no yield was predicted or adopted.\",\n  \"prediction\": null\n}\n"
    },
    {
      "path": "raw/yields/drfp_regressor/AIz-R01-LITEXP/AIZ-R01-S02/review.json",
      "sha256": "2541f3ea8ce7c4c9a396caf3961c31966bfa8c975d6dcd5a0ec4afa0736afff9",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"project-yield-review-v1\",\n  \"route_id\": \"AIz-R01-LITEXP\",\n  \"step_id\": \"AIZ-R01-S02\",\n  \"reaction_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n  \"model_id\": \"drfp_regressor\",\n  \"applicability\": \"out_of_domain\",\n  \"reaction_family\": \"hydrazine-diketone pyrazole cyclocondensation\",\n  \"training_reaction_family\": \"Buchwald-Hartwig HTE C-N coupling only\",\n  \"training_substrate_scope\": \"Buchwald-Hartwig HTE substrate panel\",\n  \"training_condition_scope\": \"HTE Buchwald-Hartwig condition panel; not these reaction conditions\",\n  \"checkpoint_identity\": \"repositories/drfp/models/buchwald-hartwig-xgb-model.json\",\n  \"checkpoint_sha256\": null,\n  \"training_sources\": [\n    \"https://github.com/rxn4chemistry/rxn_yields\",\n    \"https://github.com/reymond-group/drfp\"\n  ],\n  \"assessment\": {\n    \"reaction_family_match\": false,\n    \"substrate_scope_match\": false,\n    \"condition_scope_match\": false\n  },\n  \"reason\": \"The only existing DRFP XGBoost regressor is trained for Buchwald-Hartwig HTE C-N coupling. Claisen acylation and pyrazole cyclocondensation are outside that explicitly specialized reaction family. DRFP fingerprints were generated, but no yield was predicted or adopted.\",\n  \"prediction\": null\n}\n"
    },
    {
      "path": "raw/yields/rxn_yields/AIz-R01-LITEXP/AIZ-R01-S01/review.json",
      "sha256": "7a198abcf9fb4c938fb5bca1e7e240f7ddb69a6f8d450e7d142bd950f3ad0b94",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"project-yield-review-v1\",\n  \"route_id\": \"AIz-R01-LITEXP\",\n  \"step_id\": \"AIZ-R01-S01\",\n  \"reaction_smiles\": \"CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n  \"model_id\": \"rxn_yields\",\n  \"applicability\": \"unknown\",\n  \"reaction_family\": \"Claisen acylation / beta-diketone formation\",\n  \"training_reaction_family\": \"USPTO patent yields split by gram/milligram scale\",\n  \"training_substrate_scope\": \"Broad USPTO patents; checkpoint family and substrate neighborhood unavailable\",\n  \"training_condition_scope\": \"Reaction SMILES input; no explicit model condition fields; USPTO yield labels are noisy\",\n  \"checkpoint_identity\": \"uspto_milligram_random_test_epochs_2_pretrained_randomized/checkpoint-30204-epoch-2; raw output exploratory only\",\n  \"checkpoint_sha256\": null,\n  \"training_sources\": [\n    \"https://github.com/rxn4chemistry/rxn_yields\",\n    \"https://github.com/reymond-group/drfp\"\n  ],\n  \"assessment\": {\n    \"reaction_family_match\": null,\n    \"substrate_scope_match\": null,\n    \"condition_scope_match\": null\n  },\n  \"reason\": \"USPTO patent-yield regression split by gram/milligram product mass; broad/noisy corpus with no documented per-checkpoint reaction-family/substrate scope for these reactions. Trial CPU outputs are stored only as standardized raw values in raw/yields/yieldbert_uspto_milligram_exploratory.json; the label mean/std for conversion to percent are absent.\",\n  \"prediction\": null\n}\n"
    },
    {
      "path": "raw/yields/rxn_yields/AIz-R01-LITEXP/AIZ-R01-S02/review.json",
      "sha256": "17b65dfb28eb10e618fb24e834d7b138622a671da95b69eaadee93cc86d86617",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"format\": \"project-yield-review-v1\",\n  \"route_id\": \"AIz-R01-LITEXP\",\n  \"step_id\": \"AIZ-R01-S02\",\n  \"reaction_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n  \"model_id\": \"rxn_yields\",\n  \"applicability\": \"unknown\",\n  \"reaction_family\": \"hydrazine-diketone pyrazole cyclocondensation\",\n  \"training_reaction_family\": \"USPTO patent yields split by gram/milligram scale\",\n  \"training_substrate_scope\": \"Broad USPTO patents; checkpoint family and substrate neighborhood unavailable\",\n  \"training_condition_scope\": \"Reaction SMILES input; no explicit model condition fields; USPTO yield labels are noisy\",\n  \"checkpoint_identity\": \"uspto_milligram_random_test_epochs_2_pretrained_randomized/checkpoint-30204-epoch-2; raw output exploratory only\",\n  \"checkpoint_sha256\": null,\n  \"training_sources\": [\n    \"https://github.com/rxn4chemistry/rxn_yields\",\n    \"https://github.com/reymond-group/drfp\"\n  ],\n  \"assessment\": {\n    \"reaction_family_match\": null,\n    \"substrate_scope_match\": null,\n    \"condition_scope_match\": null\n  },\n  \"reason\": \"USPTO patent-yield regression split by gram/milligram product mass; broad/noisy corpus with no documented per-checkpoint reaction-family/substrate scope for these reactions. Trial CPU outputs are stored only as standardized raw values in raw/yields/yieldbert_uspto_milligram_exploratory.json; the label mean/std for conversion to percent are absent.\",\n  \"prediction\": null\n}\n"
    },
    {
      "path": "raw/yields/yieldbert_uspto_milligram_exploratory.json",
      "sha256": "9e98686adb85f40fb4f880b463c47561b4e357028d85da6b75132c4c3a91d35a",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"source_revision\": \"d9e6b87ce1b881978490d68bfc00021e3b48127a\",\n  \"checkpoint_scope\": \"USPTO milligram subset, random test split, 2 epochs, pretrained, randomized SMILES; checkpoint name as provided by official repository\",\n  \"outputs\": [\n    {\n      \"route_id\": \"AIz-R01-LITEXP\",\n      \"step_id\": \"AIZ-R01-S01\",\n      \"model\": \"Yield-BERT USPTO milligram random split\",\n      \"checkpoint\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\rxn_yields\\\\trained_models\\\\uspto\\\\uspto_milligram_random_test_epochs_2_pretrained_randomized\\\\checkpoint-30204-epoch-2\",\n      \"reaction_smiles\": \"CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\",\n      \"normalized_output\": 0.00802888534963131,\n      \"output_scale\": \"standardized regression value; no percent conversion\",\n      \"elapsed_seconds\": 0.398,\n      \"started_utc\": \"2026-12-14T06:16:19+00:00\",\n      \"finished_utc\": \"2026-12-14T06:16:19+00:00\",\n      \"device\": \"CPU\",\n      \"accepted_yield_percent\": null,\n      \"applicability\": \"unknown\",\n      \"reason\": \"USPTO patent yield data is noisy and split by gram/milligram product mass. The route reaction family/substrate domain is not documented for this checkpoint; actual experiment scale is unspecified; matching checkpoint training mean/std for reverse standardization is absent. Preserve raw output only; no percent yield is claimed.\"\n    },\n    {\n      \"route_id\": \"AIz-R01-LITEXP\",\n      \"step_id\": \"AIZ-R01-S02\",\n      \"model\": \"Yield-BERT USPTO milligram random split\",\n      \"checkpoint\": \"C:\\\\OrganicSynthesisWorkspace\\\\repositories\\\\rxn_yields\\\\trained_models\\\\uspto\\\\uspto_milligram_random_test_epochs_2_pretrained_randomized\\\\checkpoint-30204-epoch-2\",\n      \"reaction_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\",\n      \"normalized_output\": 0.006726166699081659,\n      \"output_scale\": \"standardized regression value; no percent conversion\",\n      \"elapsed_seconds\": 0.39,\n      \"started_utc\": \"2026-12-14T06:16:19+00:00\",\n      \"finished_utc\": \"2026-12-14T06:16:20+00:00\",\n      \"device\": \"CPU\",\n      \"accepted_yield_percent\": null,\n      \"applicability\": \"unknown\",\n      \"reason\": \"USPTO patent yield data is noisy and split by gram/milligram product mass. The route reaction family/substrate domain is not documented for this checkpoint; actual experiment scale is unspecified; matching checkpoint training mean/std for reverse standardization is absent. Preserve raw output only; no percent yield is claimed.\"\n    }\n  ]\n}\n"
    }
  ],
  "figures": [
    {
      "path": "analysis/experiment03/figures/celecoxib_2d_structure.png",
      "bytes": 60945,
      "sha256": "01c227a75fd25f24390b98881de1a0ebb822786a34c6d771b8af4c8b3dd4ac97"
    },
    {
      "path": "analysis/experiment03/figures/celecoxib_mopac_experiment03_best_arc_3d.png",
      "bytes": 76662,
      "sha256": "ee0c4ef4e73c849edb90a9ce0fb945d265c82753ea7ce699237f3100484113de"
    },
    {
      "path": "analysis/experiment03/figures/condition_candidates_comparison_table.png",
      "bytes": 95229,
      "sha256": "9d7249a873584bbdb97cc58f04eaa4c8b51fc9103c2fe0ff2b0664d5003f7b65"
    },
    {
      "path": "analysis/experiment03/figures/model_and_analysis_status.png",
      "bytes": 117671,
      "sha256": "80187e0b44cb0c687fd5120da101ec8e52ae5d70e3ef833b26a16a53a8418d36"
    },
    {
      "path": "analysis/experiment03/figures/mopac_experiment03_best_descriptors_and_gnorm.png",
      "bytes": 136726,
      "sha256": "850c5091d184f78b02df1a476af011b1fbd1b57ce315009ffcb3df093ffa2df1"
    },
    {
      "path": "analysis/experiment03/figures/representative_two_step_route.png",
      "bytes": 164356,
      "sha256": "20560a4dc45a80916b25b8a89b88e2bf3c4c7d47799a01b2a2080ba09b72966b"
    },
    {
      "path": "analysis/experiment03/figures/yield_evidence_status.png",
      "bytes": 51389,
      "sha256": "c0a9556aed67446ad2444a3cf19c771ea809f094f5bffe9042d9c63619479cfd"
    },
    {
      "path": "analysis/experiment05/drfp_domain_support.png",
      "bytes": 45673,
      "sha256": "c1e8eab7b8973d16d7fdb0ae1d80b7d6c2631f4f15c48f6cc330257ba663f767"
    },
    {
      "path": "analysis/experiment05/drfp_holdout_vs_baseline.png",
      "bytes": 34302,
      "sha256": "0838fc6458a9b2386c1d2bceb06e52c574c7550f4a596c571f4eeb1d8aa943ac"
    },
    {
      "path": "analysis/experiment06/figures/discovery_studio_2025_client_view_fit.png",
      "bytes": 8591,
      "sha256": "2f062456c067352d047d81236faaffa89fa04f3c7473290e2c6449b098ea674e"
    },
    {
      "path": "analysis/experiment06/figures/discovery_studio_2025_cpk_view_evidence.png",
      "bytes": 85664,
      "sha256": "6ea6155ddf13d65bd7fa180e8656867221bb7a05c054b604e1cdcbbc893015e8"
    },
    {
      "path": "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
      "bytes": 115841,
      "sha256": "bf08c464f9291a09f6d5dc0431e80835c6a86da369111ebabbf169178dadb8cb"
    },
    {
      "path": "analysis/experiment06/figures/discovery_studio_celecoxib_viewport.png",
      "bytes": 325976,
      "sha256": "151524b731c23c49fdaaac6293b33135de515ceacf39afff8c9b683875d84cdd"
    },
    {
      "path": "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
      "bytes": 68461,
      "sha256": "9cfa9d9fe51b50d6474630e414fba47ad247413ba81a9069fd9ac18b5fb77557"
    },
    {
      "path": "analysis/experiment06/figures/discovery_studio_intermediate_s01_viewport.png",
      "bytes": 49623,
      "sha256": "b93ac96e9da4177c900c8ed2c7dec583bbf4a75e1376da031ddd5bca33baa98d"
    },
    {
      "path": "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png",
      "bytes": 71549,
      "sha256": "53c36d5260e9bc02d191429fe4b0a3e86096643b9415d2e9de190129a19b0f47"
    },
    {
      "path": "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_fit.png",
      "bytes": 256526,
      "sha256": "07c11822babfb48e02d5e2fa154bce71892a3eabad53660c51d3a9f11b8a2a20"
    },
    {
      "path": "analysis/experiment06/figures/ds_intermediate_fit.png",
      "bytes": 270985,
      "sha256": "96da85b01897e016811e3e1e27ca26d75f767e07ec67afcc9db4f53e0e8c2ab2"
    },
    {
      "path": "analysis/experiment07/figures/4-methylacetophenone_atom_indices.png",
      "bytes": 33687,
      "sha256": "9e568cef6bb44e87253eec63266d1e21035c9754514669b437b582cf80e3d838"
    },
    {
      "path": "analysis/experiment07/figures/4-sulfamidophenylhydrazine_atom_indices.png",
      "bytes": 44296,
      "sha256": "f28dd401b42b9675ec707cc02e70bd36d66bffc8f3fba27135495d4f271f4054"
    },
    {
      "path": "analysis/experiment07/figures/approach_accessibility_summary.png",
      "bytes": 113398,
      "sha256": "a6fdc8fd2ea610eee52814f5bebfe697f397b12baee08df54fc19ea851137a18"
    },
    {
      "path": "analysis/experiment07/figures/diketone_atom_indices.png",
      "bytes": 46854,
      "sha256": "258233535642012953928b2c9c27a3b5f2264f6086b3fe4b30d93ab875bcf5bb"
    },
    {
      "path": "analysis/experiment07/figures/epi_s01_temperature_mp_comparison.png",
      "bytes": 43466,
      "sha256": "efadba97070c7313b89041ee6f9c3d406fccbe69ec9da25527a2471a7bf92ab4"
    },
    {
      "path": "analysis/experiment07/figures/ethyl_trifluoroacetate_atom_indices.png",
      "bytes": 36405,
      "sha256": "fb04b314f306642d7343a816f606047ae8b8b33e58ba0a357070efde2da9954b"
    },
    {
      "path": "analysis/experiment07/figures/reaction_center_approach_vectors_3d.png",
      "bytes": 348436,
      "sha256": "3502d6d3b506cc0a777da65031d72dfba8a643390e46b02d5ac287fb5b0c9cb3"
    },
    {
      "path": "analysis/experiment08/figures/askcos_temperature_epi_mp_comparison.png",
      "bytes": 108591,
      "sha256": "2e749a5adc5980746adc67327c4d5df7c5a04d16158ef76b3be107db4587a342"
    },
    {
      "path": "analysis/experiment08/figures/celecoxib_full_two_step_route.png",
      "bytes": 252437,
      "sha256": "cc053693d5365fb777e2bb47adb13ee85839004a34ee0a6f4fc5ff52e50f1fbe"
    },
    {
      "path": "analysis/experiment08/figures/epi_s01_temperature.png",
      "bytes": 80287,
      "sha256": "e3c2e3b5499f9dcd786d1de9abc25656cc063c4d00af6b04587811df98bd3e2e"
    },
    {
      "path": "analysis/experiment08/figures/epi_s02_temperature.png",
      "bytes": 82120,
      "sha256": "62f0dae2ead667ff1afa1734fc7400de636fb364126a1f4d388b15d45153c5ad"
    },
    {
      "path": "analysis/experiment08/figures/reaction_center_atom_mapping.png",
      "bytes": 81018,
      "sha256": "83234215ed3b646ad3014049053529aa584f88723d58efa45354bba9b584ba55"
    }
  ],
  "figure_manifests": [
    {
      "path": "analysis/experiment08/figure_manifest.json",
      "sha256": "677aa0befc566b07472f5960a9688524f94e8150ab23c12d2055f0b23db82d0e",
      "hash_normalization": "UTF-8 BOM removed; CRLF/CR normalized to LF",
      "content": "{\n  \"schema_version\": 1,\n  \"figure_id\": \"celecoxib_full_two_step_route\",\n  \"route_id\": \"AIz-R01-LITEXP\",\n  \"source_results\": \"runs/celecoxib-20261214-experiment01-askcos-local/results.json\",\n  \"source_results_sha256\": \"0cd664cad9947d96efb4e2ff764c0e213c14d85ee2bc257c19f5e799666ed456\",\n  \"source_steps\": [\n    {\n      \"step_id\": \"AIZ-R01-S01\",\n      \"source_type\": \"literature_expansion_not_ai_prediction\",\n      \"reaction_smiles\": \"CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1\"\n    },\n    {\n      \"step_id\": \"AIZ-R01-S02\",\n      \"source_type\": \"AiZynthFinder_R01_literature_matched\",\n      \"reaction_smiles\": \"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1\"\n    }\n  ],\n  \"script\": \"scripts/draw_full_route.py\",\n  \"script_sha256\": \"c7ae9403e5f07dff7766daadf5b49d05ca09e5da05d49c683ef99835b03713c2\",\n  \"figure\": \"runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/figures/celecoxib_full_two_step_route.png\",\n  \"figure_sha256\": \"cc053693d5365fb777e2bb47adb13ee85839004a34ee0a6f4fc5ff52e50f1fbe\",\n  \"pixels\": {\n    \"width\": 3000,\n    \"height\": 1740\n  },\n  \"dpi\": 300,\n  \"target_inchikey\": \"RZEKVGVHFLEQIL-UHFFFAOYSA-N\",\n  \"figure_type\": \"RDKit 2D reaction scheme; derived from saved route SMILES\"\n}\n"
    }
  ],
  "experiment_followups": {
    "experiment02_summary": "See analysis/experiment02/EXPERIMENT02_REPORT.md and analysis/experiment02/mopac/parsed/mopac_results.json",
    "experiment03_followup": {
      "status": "completed_partial",
      "report": "analysis/experiment03/EXPERIMENT03_REPORT.md",
      "mopac_comparison": "analysis/experiment03/mopac_best_results.json",
      "mopac_additional_attempts_per_molecule_max": 2,
      "mopac_total_additional_runtime_seconds": 43.969,
      "mopac_gnorm_target_met_count": 0,
      "school_remaining_tasks": "../../school_handoff/SCHOOL_START_PROMPT_KO.txt",
      "solar_pro4_called": false,
      "final_report_written": false
    },
    "experiment04_followup": {
      "status": "source_review_complete_approvals_pending",
      "report": "analysis/experiment04/EXPERIMENT04_REPORT.md",
      "source_audit": "analysis/experiment04/source_audit.json",
      "approval_queue": "analysis/experiment04/approval_queue.json",
      "environment": "analysis/experiment04/environment_harness_status.json",
      "validation": "analysis/experiment04/validation_experiment04.json",
      "new_downloads": 0,
      "new_installs": 0,
      "new_ai_inference_calls": 0,
      "accepted_ai_yields_percent": {
        "AIZ-R01-S01": null,
        "AIZ-R01-S02": null
      },
      "mopac_rerun": false,
      "solar_pro4_called": false,
      "final_report_written": false
    },
    "experiment05_followup": {
      "status": "completed_partial_approval_gates_pending",
      "report": "analysis/experiment05/EXPERIMENT05_REPORT.md",
      "data_audit": "analysis/experiment05/uspto_yield_audit.json",
      "drfp_metrics": "analysis/experiment05/drfp_rf_metrics.json",
      "domain_assessment": "analysis/experiment05/drfp_domain_summary.json",
      "download_verification": "analysis/experiment05/download_verification.json",
      "software_security_review": "analysis/experiment05/software_security_review.json",
      "dataset_downloaded_bytes": 14327237,
      "epi_downloaded_bytes": 92877272,
      "official_split_leakage_detected": true,
      "accepted_ai_yield_percent": {
        "AIZ-R01-S01": null,
        "AIZ-R01-S02": null
      },
      "epi_executed": false,
      "pi_feynman_installed": false,
      "solar_pro4_called": false,
      "final_report_written": false
    },
    "experiment06_followup": {
      "status": "partial_laptop_followup",
      "report": "analysis/experiment06/EXPERIMENT06_REPORT.md",
      "results": "analysis/experiment06/experiment06_results.json",
      "discovery_studio": "initial_frame_incomplete_followed_by_verified_full_structure_visualizations",
      "initial_discovery_studio_status": "partial_visualization_capture_frame_incomplete",
      "epi_suite": "INFERENCE_VERIFIED_PARTIAL_PROPERTY_SCOPE",
      "pi": "installed_cli_verified_no_model_call",
      "feynman": "installed_version_verified_help_timeout_no_model_call",
      "prior_inference_repeated": false,
      "solar_pro4_called": false,
      "final_report_written": false,
      "latest_addendum": "WSKOWWIN v1.42 water-solubility inference and complete DS structure framing",
      "wskowwin_status": "INFERENCE_VERIFIED",
      "wskowwin_raw": {
        "path": "analysis/experiment06/epi_suite/wskowwin_v1.42_celecoxib.dat",
        "sha256": "eef6e726f45e3a0b9d0bfaa92812a23329b817fd538bc65699ef2afcec1cc24d"
      },
      "discovery_studio_followup_status": "VISUALIZATION_CAPTURE_VERIFIED",
      "discovery_studio_images": [
        {
          "compound": "Celecoxib",
          "path": "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
          "sha256": "bf08c464f9291a09f6d5dc0431e80835c6a86da369111ebabbf169178dadb8cb",
          "operation": "existing six-entry SDF opened; full 3D CPK structure visible in viewport; figure is a crop of the application screenshot"
        },
        {
          "compound": "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione",
          "path": "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png",
          "sha256": "9cfa9d9fe51b50d6474630e414fba47ad247413ba81a9069fd9ac18b5fb77557",
          "operation": "existing SDF-derived one-entry view; View > Transform > Fit To Screen"
        },
        {
          "compound": "4-sulfamidophenylhydrazine",
          "path": "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png",
          "sha256": "53c36d5260e9bc02d191429fe4b0a3e86096643b9415d2e9de190129a19b0f47",
          "operation": "existing SDF-derived one-entry view; View > Transform > Fit To Screen; figure is a crop of the application screenshot"
        }
      ]
    },
    "experiment07_followup": {
      "status": "partial_success",
      "report": "analysis/experiment07/EXPERIMENT07_REPORT.md",
      "results": "analysis/experiment07/experiment07_results.json",
      "status_table": "analysis/experiment07/model_status.csv",
      "manifest": "analysis/experiment07/experiment07_manifest.json",
      "manifest_sha256": "b85063726f4726c60b00e138b4e3f5a1cbbb188d65ef13bbf26126736556d7ba",
      "summary": "One new MPBPWIN analyte; three unavailable; MOPAC applicability review; RDKit accessibility descriptors; harness comparison not run."
    },
    "experiment08_followup": {
      "status": "partial_success",
      "report": "analysis/experiment08/EXPERIMENT08_REPORT.md",
      "results": "analysis/experiment08/experiment08_results.json",
      "status_table": "analysis/experiment08/model_status.csv",
      "manifest": "analysis/experiment08/experiment08_manifest.json",
      "manifest_sha256": "965059c020ff8d7415c1bfb04c3a3af9169b99a824c6b8715fbcb83cb913704b",
      "summary": "Three additional MPBPWIN outputs verified by input SMILES; RDKit reaction-center illustration and phase comparison generated. User resumed Discovery Studio; existing six-structure SDF loaded but Graphics viewport remained black, so no new DS reaction-center visualization was completed. Same-model harness calls remain unrun due unverified provider/cost/quota.",
      "solar_pro4_called": false,
      "final_report_written": false,
      "discovery_studio_retry": "FAILED_RENDER_BLACK_GRAPHICS_VIEW"
    }
  },
  "note": "Readiness checks provenance structure, not chemical validity or experimental success."
}
```
