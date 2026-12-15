#!/usr/bin/env python3
"""Append actual EPI WSKOWWIN and Discovery Studio follow-up evidence to Experiment06."""
from __future__ import annotations

import csv
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN_ID = "celecoxib-20261214-experiment01-askcos-local"
RUN = ROOT / "runs" / RUN_ID
OUT = RUN / "analysis" / "experiment06"
TARGET = "RZEKVGVHFLEQIL-UHFFFAOYSA-N"


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path: Path, obj: object) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    results_path = OUT / "experiment06_results.json"
    report_path = OUT / "EXPERIMENT06_REPORT.md"
    dat = OUT / "epi_suite" / "wskowwin_v1.42_celecoxib.dat"
    screen = OUT / "epi_suite" / "wskowwin_result_screen.png"
    ds_celecoxib = OUT / "figures" / "discovery_studio_celecoxib_figure.png"
    ds_celecoxib_capture = OUT / "figures" / "discovery_studio_celecoxib_viewport.png"
    ds_diketone_source = OUT / "figures" / "ds_intermediate_fit.png"
    ds_hydrazine = OUT / "figures" / "discovery_studio_sulfamidophenylhydrazine_figure.png"
    ds_hydrazine_capture = OUT / "figures" / "discovery_studio_sulfamidophenylhydrazine_fit.png"
    required = (results_path, report_path, dat, screen, ds_celecoxib, ds_celecoxib_capture, ds_diketone_source, ds_hydrazine, ds_hydrazine_capture)
    missing = [str(p) for p in required if not p.is_file()]
    if missing:
        raise FileNotFoundError("Missing actual Experiment06 evidence: " + ", ".join(missing))
    raw = dat.read_text(encoding="utf-8", errors="replace")
    for marker in ("Water Sol: 4.341 mg/L", "Log Water Solubility", "WSKOW v1.42", "3.47 (user entered)"):
        if marker not in raw:
            raise ValueError(f"Original WSKOWWIN result does not contain: {marker}")

    # Exact text copy makes the application's plain-text output available in the
    # UTF-8 evidence bundle while the original .dat remains preserved unchanged.
    raw_copy = OUT / "epi_suite" / "wskowwin_original_output_copy.txt"
    shutil.copyfile(dat, raw_copy)
    data = json.loads(results_path.read_text(encoding="utf-8"))
    if data.get("inchikey") != TARGET:
        raise ValueError("Experiment06 target InChIKey changed")
    if data.get("epi_suite", {}).get("followup_wskowwin"):
        recorded = data["epi_suite"]["followup_wskowwin"]
        if recorded.get("raw_application_output", {}).get("sha256") != sha(dat):
            raise ValueError("Existing WSKOWWIN record points to different raw bytes; refusing to rewrite history")
        if not data.get("discovery_studio_followup", {}).get("images"):
            raise ValueError("WSKOWWIN exists but Discovery Studio follow-up is incomplete")
        print(json.dumps({"status": "already_recorded_and_preserved", "wskowwin_mg_L": recorded["output"]["value"], "experiment06_json": str(results_path.relative_to(ROOT))}, ensure_ascii=False, indent=2))
        return
    old_water = data.get("epi_suite", {}).get("predicted_properties", {}).get("water_solubility")
    if old_water is not None:
        raise ValueError("Refusing to overwrite a previously populated water-solubility result")

    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    wskow = {
        "status": "INFERENCE_VERIFIED",
        "program": "EPA EPI Suite GUI",
        "suite_window_version": "EPI v4.10 (observed)",
        "module": "WSKOW v1.42",
        "input_smiles": "CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F",
        "temperature_c": 25,
        "melting_point_input": None,
        "log_kow_input": {"value": 3.47, "unit": "dimensionless", "source": "previously recorded KOWWIN v1.68 result; entered as user value; KOWWIN was not rerun"},
        "output": {"value": 4.341, "unit": "mg/L", "basis": "water solubility at 25 deg C"},
        "log_solubility": {"value": -4.944, "unit": "log10(mol/L)"},
        "equation_reported": "Log S (mol/L) = 0.796 - 0.854 log Kow - 0.00728 MW + Correction; used when melting point is not available",
        "correction_factors": "No applicable correction factors",
        "raw_application_output": {"path": "analysis/experiment06/epi_suite/wskowwin_v1.42_celecoxib.dat", "sha256": sha(dat)},
        "bundle_text_copy": {"path": "analysis/experiment06/epi_suite/wskowwin_original_output_copy.txt", "sha256": sha(raw_copy), "byte_identical_to_dat": dat.read_bytes() == raw_copy.read_bytes()},
        "screen_evidence": {"path": "analysis/experiment06/epi_suite/wskowwin_result_screen.png", "sha256": sha(screen)},
        "completed_utc": stamp,
        "limitations": ["screening estimate, not an experimental measurement", "no melting point was supplied", "the result depends on the previously obtained log Kow 3.47", "no other EPI property module was rerun"],
    }
    data["epi_suite"]["followup_wskowwin"] = wskow
    data["epi_suite"]["predicted_properties"]["water_solubility"] = {
        "value": 4.341, "unit": "mg/L at 25 deg C", "method": "WSKOW v1.42", "input_log_kow": 3.47,
        "raw_path": wskow["raw_application_output"]["path"], "previously_not_run": True,
    }

    ds_images = [
        {"compound": "Celecoxib", "path": "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png", "sha256": sha(ds_celecoxib), "source_capture": {"path": "analysis/experiment06/figures/discovery_studio_celecoxib_viewport.png", "sha256": sha(ds_celecoxib_capture)}, "operation": "existing six-entry SDF opened; full 3D CPK structure visible in viewport; figure is a crop of the application screenshot"},
        {"compound": "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione", "path": "analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png", "sha256": sha(OUT / "figures" / "discovery_studio_diketone_intermediate_fit.png"), "source_capture": {"path": "analysis/experiment06/figures/ds_intermediate_fit.png", "sha256": sha(ds_diketone_source)}, "operation": "existing SDF-derived one-entry view; View > Transform > Fit To Screen"},
        {"compound": "4-sulfamidophenylhydrazine", "path": "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png", "sha256": sha(ds_hydrazine), "source_capture": {"path": "analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_fit.png", "sha256": sha(ds_hydrazine_capture)}, "operation": "existing SDF-derived one-entry view; View > Transform > Fit To Screen; figure is a crop of the application screenshot"},
    ]
    # Keep original initial capture in its historical field; append current visual evidence.
    data["discovery_studio_followup"] = {
        "status": "VISUALIZATION_CAPTURE_VERIFIED",
        "product": "BIOVIA Discovery Studio 2025 Client",
        "version": "25.1.0.24284",
        "source_sdf": "school_handoff/structures/celecoxib_route_structures_3d.sdf",
        "source_coordinates": "Existing RDKit ETKDGv3/MMFF conformers; not MOPAC-optimized coordinates",
        "operations_observed": ["opened existing source SDF", "used 3D graphics/CPK view", "used View > Transform > Fit To Screen on one-entry intermediate views", "captured full structures; report figures are uncropped viewport regions from application screenshots"],
        "images": ds_images,
        "calculations_performed": [],
        "accessibility_analysis": "not performed",
        "limitations": ["visual inspection only", "no geometry optimization or chemical calculation", "images show conformer visualizations and do not validate reactive accessibility"],
        "completed_utc": stamp,
    }
    write_json(results_path, data)

    report_addendum = f"""

## Experiment06 후속 작업 — WSKOWWIN 및 Discovery Studio 화면 맞춤

이 절은 앞서 저장한 Experiment06 이력에 추가한 후속 기록이다. 기존 KOWWIN 및 MPBPWIN 결과는 재실행하지 않았다.

### 물 용해도: WSKOWWIN

기존 설치본의 `Wskowwin v1.42` 모듈에 Celecoxib SMILES를 넣어 실행했다. 녹는점 입력은 비워 두었고, 기존 KOWWIN v1.68에서 확보한 log Kow 3.47을 사용자 입력값으로 전달했다. 해당 계산에서 KOWWIN을 다시 실행하지 않았다. WSKOWWIN 화면의 계산식은 녹는점이 없을 때 `Log S (mol/L) = 0.796 − 0.854 log Kow − 0.00728 MW + Correction`이며, 적용된 보정 인자는 없다고 표시됐다.

| 출력 | 값 | 단위/조건 | 출처 |
|---|---:|---|---|
| 물 용해도 | 4.341 | mg/L, 25 °C | WSKOW v1.42 실제 GUI 출력 |
| log 물 용해도 | −4.944 | log10(mol/L) | WSKOW v1.42 실제 GUI 출력 |

원본 결과 파일은 `analysis/experiment06/epi_suite/wskowwin_v1.42_celecoxib.dat`이며 SHA-256은 `{sha(dat)}`이다. 화면 증거는 `analysis/experiment06/epi_suite/wskowwin_result_screen.png`에 저장했다. JSON에는 입력 log Kow, 계산식, 단위, 원본 경로 및 해시를 기록했다. 이 값은 log Kow 입력에 의존하는 모델 추정치이며 실험 측정 용해도가 아니다.

### Discovery Studio 구조 이미지

기존 `school_handoff/structures/celecoxib_route_structures_3d.sdf`의 좌표를 사용했다. Celecoxib의 전체 CPK 구조와, 별도 1-구조 뷰에서 `View > Transform > Fit To Screen`으로 맞춘 diketone 및 4-sulfamidophenylhydrazine 중간체를 저장했다. 이미지 목록과 SHA-256은 `experiment06_results.json`의 `discovery_studio_followup.images`에 있다. 이 구조들은 기존 RDKit ETKDGv3/MMFF 시각화 conformer이며 MOPAC 최적화 좌표가 아니다. 프로그램에서는 시각화만 수행했고 계산, 반응성 또는 입체 접근성 분석은 수행하지 않았다.

새 이미지: `analysis/experiment06/figures/discovery_studio_celecoxib_figure.png`, `analysis/experiment06/figures/discovery_studio_diketone_intermediate_fit.png`, `analysis/experiment06/figures/discovery_studio_sulfamidophenylhydrazine_figure.png`. 이 PNG는 Discovery Studio 화면 캡처에서 분자 뷰포트 영역만 자른 그림이며 분자 좌표나 결합은 편집하지 않았다.

완료 시각(UTC): {stamp}. Solar Pro 4 호출 및 최종 보고서 본문 작성은 수행하지 않았다.
"""
    existing = report_path.read_text(encoding="utf-8")
    if "Experiment06 후속 작업 — WSKOWWIN 및 Discovery Studio 화면 맞춤" not in existing:
        report_path.write_text(existing.rstrip() + report_addendum + "\n", encoding="utf-8")

    with (OUT / "model_status.csv").open("a", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["EPA WSKOWWIN", "INFERENCE_VERIFIED", "WSKOW v1.42; 4.341 mg/L at 25 deg C; existing log Kow 3.47 supplied; original .dat and screenshot saved"])
        writer.writerow(["Discovery Studio visual follow-up", "VISUALIZATION_CAPTURE_VERIFIED", "Celecoxib and two intermediates fully visible after fit; no calculations or accessibility analysis"])

    manifest_path = RUN / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    follow = manifest.setdefault("experiment06_followup", {})
    follow["latest_addendum"] = "WSKOWWIN v1.42 water-solubility inference and complete DS structure framing"
    follow["wskowwin_status"] = "INFERENCE_VERIFIED"
    follow["wskowwin_raw"] = wskow["raw_application_output"]
    follow["discovery_studio_followup_status"] = "VISUALIZATION_CAPTURE_VERIFIED"
    follow["discovery_studio_images"] = ds_images
    follow["solar_pro4_called"] = False
    follow["final_report_written"] = False
    write_json(manifest_path, manifest)

    results_run_path = RUN / "results.json"
    results_run = json.loads(results_run_path.read_text(encoding="utf-8"))
    supplementary = results_run.setdefault("supplementary_analyses", {})
    supplementary["episuite_wskowwin"] = {
        "status": "INFERENCE_VERIFIED", "raw_path": "analysis/experiment06/experiment06_results.json",
        "report_path": "analysis/experiment06/epi_suite/wskowwin_original_output_copy.txt",
        "figure_paths": ["analysis/experiment06/epi_suite/wskowwin_result_screen.png"],
        "prediction": data["epi_suite"]["predicted_properties"]["water_solubility"],
    }
    supplementary["discovery_studio_followup"] = {
        "status": "VISUALIZATION_CAPTURE_VERIFIED", "raw_path": "analysis/experiment06/experiment06_results.json",
        "report_path": "analysis/experiment06/EXPERIMENT06_REPORT.md",
        "figure_paths": [item["path"] for item in ds_images], "calculations": [],
        "limitation": "Existing RDKit visualization conformers only; no optimization or accessibility analysis.",
    }
    supplementary["experiment06"]["status"] = "partial_laptop_followup_with_wskowwin_and_complete_ds_visuals"
    supplementary["experiment06"]["figure_paths"] = [item["path"] for item in ds_images] + ["analysis/experiment06/epi_suite/wskowwin_result_screen.png"]
    write_json(results_run_path, results_run)

    follow_manifest = {
        "experiment_id": "experiment06-followup-2026-12-15",
        "parent_run_id": RUN_ID,
        "created_utc": stamp,
        "artifacts": [
            {"path": x["path"], "sha256": x["sha256"]} for x in ds_images
        ] + [
            {"path": wskow["raw_application_output"]["path"], "sha256": wskow["raw_application_output"]["sha256"]},
            {"path": "analysis/experiment06/epi_suite/wskowwin_result_screen.png", "sha256": wskow["screen_evidence"]["sha256"]},
            {"path": "analysis/experiment06/epi_suite/wskowwin_original_output_copy.txt", "sha256": wskow["bundle_text_copy"]["sha256"]},
        ],
        "no_model_reexecution": True,
        "solar_pro4_called": False,
    }
    write_json(OUT / "followup_manifest.json", follow_manifest)
    print(json.dumps({"wskowwin_mg_L": 4.341, "wskowwin_logS": -4.944, "raw_sha256": sha(dat), "discovery_studio_images": len(ds_images), "followup_manifest": str((OUT / "followup_manifest.json").relative_to(ROOT))}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
