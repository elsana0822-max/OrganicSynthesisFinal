#!/usr/bin/env python3
"""Attach Experiment06's notebook follow-up evidence to the integrated run.

This script is an offline record builder. It does not launch external models or
software, modify the system, or read/write credentials.
"""
from __future__ import annotations

import csv
import hashlib
import json
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parents[1]
RUN_ID = "celecoxib-20261214-experiment01-askcos-local"
RUN = ROOT / "runs" / RUN_ID
OUT = RUN / "analysis" / "experiment06"
PREFIX = Path(r"C:\OrganicSynthesisWorkspace\environments\experiment06-node-prefix")
NPM_CACHE = Path(r"C:\OrganicSynthesisWorkspace\cache\experiment06-npm")
EPI_EXTRACT = Path(r"C:\OrganicSynthesisWorkspace\installation\episuite\extract")
DS_EXE = Path(r"C:\Program Files\BIOVIA\Discovery Studio 2025\bin\DiscoveryStudio2025.exe")
DS_IMAGE = OUT / "figures" / "discovery_studio_2025_cpk_view_evidence.png"
EPI_DIR = WORKSPACE / "installation" / "episuite" / "extract"
EPI_APP = Path(r"C:\EPISUITE41\EPIWINNT.exe")
EPI_INSTALL_ROOT = EPI_APP.parent
EPI_OUTPUT = OUT / "epi_suite" / "celecoxib_epiw_summary_transcription.txt"
EPI_IMAGE = OUT / "epi_suite" / "celecoxib_epiw_summary_original.png"
EPI_EXE = WORKSPACE / "installation" / "episuite" / "experiment05-downloads" / "episetup_v411_3.exe"
EPI_ZIP = WORKSPACE / "installation" / "episuite" / "experiment05-downloads" / "epi_2017_july19_update_files.zip"
TARGET_INCHIKEY = "RZEKVGVHFLEQIL-UHFFFAOYSA-N"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def command_output(args: list[str], cwd: Path | None = None) -> tuple[int, str]:
    result = subprocess.run(args, cwd=cwd, text=True, capture_output=True, timeout=15)
    return result.returncode, (result.stdout + result.stderr).strip()


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def directory_bytes(path: Path) -> int:
    if not path.exists():
        return 0
    return sum(item.stat().st_size for item in path.rglob("*") if item.is_file())


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    prior_e06 = OUT / "experiment06_results.json"
    if prior_e06.is_file():
        previous = json.loads(prior_e06.read_text(encoding="utf-8"))
        if previous.get("epi_suite", {}).get("followup_wskowwin") or previous.get("discovery_studio_followup"):
            raise RuntimeError("A later Experiment06 follow-up already exists; refusing to overwrite it. Use append_experiment06_followup.py or add a new dated follow-up.")
    result_path = RUN / "results.json"
    bundle_path = RUN / "report_bundle.json"
    manifest_path = RUN / "manifest.json"
    config_path = RUN / "config.json"
    origin_path = RUN / "run_origin.json"
    for path in (result_path, bundle_path, manifest_path, config_path, origin_path):
        if not path.is_file():
            raise FileNotFoundError(path)

    results = json.loads(result_path.read_text(encoding="utf-8"))
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    origin = json.loads(origin_path.read_text(encoding="utf-8"))
    if results.get("selected_route_id") != "AIz-R01-LITEXP":
        raise ValueError("Integrated run no longer points to the verified representative route")
    if bundle.get("run_id") != RUN_ID or manifest.get("run_id") != RUN_ID:
        raise ValueError("Integrated run identity mismatch")
    if bundle.get("target", {}).get("inchikey") != TARGET_INCHIKEY:
        raise ValueError("Target structure identity mismatch")

    free_bytes = shutil.disk_usage(ROOT.drive or ROOT).free
    ds_file_ok = DS_EXE.is_file()
    ds_image_ok = DS_IMAGE.is_file()
    epi_exe_ok = EPI_EXE.is_file()
    epi_zip_ok = EPI_ZIP.is_file()
    epi_setup_ok = (EPI_DIR / "setup.exe").is_file()
    epi_app_ok = EPI_APP.is_file()
    epi_output_ok = EPI_OUTPUT.is_file() and EPI_IMAGE.is_file()
    npm_bin = PREFIX / "node_modules" / ".bin"

    ds = {
        "status": "partial_visualization_capture_frame_incomplete" if ds_file_ok and ds_image_ok else "partial_client_launch_only",
        "product": "BIOVIA Discovery Studio 2025 Client",
        "version": "25.1.0.24284",
        "executable": str(DS_EXE),
        "launch_verified": ds_file_ok,
        "input_sdf": "school_handoff/structures/celecoxib_route_structures_3d.sdf",
        "input_entries": 6,
        "input_coordinates": "RDKit ETKDGv3/MMFF visualization conformers; not MOPAC optimized coordinates",
        "operations_observed": ["SDF opened", "3D graphics view shown", "CPK display style selected"],
        "actual_calculations": [],
        "accessibility_analysis": "not performed",
        "image": {
            "path": "analysis/experiment06/figures/discovery_studio_2025_cpk_view_evidence.png",
            "sha256": sha256(DS_IMAGE) if ds_image_ok else None,
            "usable_as_final_structure_figure": False,
            "limitation": "Client capture confirms the CPK view attempt but the molecule is clipped by viewport framing; do not use as a complete report structure image.",
        },
        "license_or_additional_feature": "Existing installed Client launched; no feature unlock or license change was attempted.",
    }

    epi = {
        "status": "INFERENCE_VERIFIED_PARTIAL_PROPERTY_SCOPE",
        "official_page": "https://www.epa.gov/tsca-screening-tools/download-epi-suitetm-estimation-program-interface-v411",
        "installer": {
            "workspace_relative_path": "installation/episuite/experiment05-downloads/episetup_v411_3.exe",
            "present": epi_exe_ok,
            "bytes": EPI_EXE.stat().st_size if epi_exe_ok else None,
            "sha256": sha256(EPI_EXE) if epi_exe_ok else None,
            "previously_verified_record_sha256": "9b1f39d38d2daa5ebc539eccd87acac9d6d12f2a13a67aecb3a8e2d39dfe1b91",
        },
        "update_archive": {
            "workspace_relative_path": "installation/episuite/experiment05-downloads/epi_2017_july19_update_files.zip",
            "present": epi_zip_ok,
            "bytes": EPI_ZIP.stat().st_size if epi_zip_ok else None,
            "sha256": sha256(EPI_ZIP) if epi_zip_ok else None,
            "previously_verified_record_sha256": "237b878e90a1a0b1990d49e86cfa47c3133b89bab877642be6bbe42555e2e30",
        },
        "self_extractor_started": True,
        "extraction_completed": epi_setup_ok,
        "installation_attempted": True,
        "installation_directory": "C:/EPISUITE41" if epi_app_ok else None,
        "installation_location_outside_workspace": epi_app_ok,
        "installation_tree_bytes": directory_bytes(EPI_INSTALL_ROOT),
        "installer_sha256": sha256(EPI_EXE) if epi_exe_ok else None,
        "setup_exe_sha256": sha256(EPI_DIR / "setup.exe") if epi_setup_ok else None,
        "setup_exe_authenticode_status": "NotSigned" if epi_setup_ok else None,
        "application_sha256": sha256(EPI_APP) if epi_app_ok else None,
        "application": {"path": "C:/EPISUITE41/EPIWINNT.exe", "window_version": "EPI v4.10", "modules": {"KOWWIN": "v1.68", "MPBPWIN": "v1.43"}} if epi_app_ok else None,
        "model_execution": bool(epi_output_ok),
        "execution_method": "EPI Suite GUI: EPIWINNT.exe; Celecoxib SMILES; CALCULATE; confirmed and ran KOWWIN",
        "execution_started_local": "2026-12-15 02:34:45 Asia/Seoul",
        "execution_exit_code": None,
        "input_smiles": "CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F",
        "input_formula_and_mw_as_reported": {"formula": "C17H14F3N3O2S", "molecular_weight": 381.37},
        "predicted_properties": ({
            "log_kow": {"value": 3.47, "unit": "dimensionless", "method": "KOWWIN v1.68"},
            "boiling_point": {"value": 500.04, "unit": "deg C", "method": "MPBPWIN v1.43; adapted Stein & Brown"},
            "melting_point": {"value": 212.62, "unit": "deg C", "method": "MPBPWIN v1.43; mean of weighted MP"},
            "vapor_pressure_25C": [{"value": 1.19e-9, "unit": "mm Hg", "method": "MPBPWIN modified Grain"}, {"value": 1.59e-7, "unit": "Pa", "method": "MPBPWIN modified Grain"}],
            "subcooled_liquid_vapor_pressure_25C": [{"value": 2.74e-8, "unit": "mm Hg", "method": "MPBPWIN Mod-Grain"}, {"value": 3.65e-6, "unit": "Pa", "method": "MPBPWIN Mod-Grain"}],
            "water_solubility": None,
            "reported_experimental_database_melting_point": {"value": 158, "unit": "deg C", "note": "EPI output labels this experimental database value; not a model prediction and not independently verified here."},
        } if epi_output_ok else None),
        "raw_output_path": "analysis/experiment06/epi_suite/celecoxib_epiw_summary_original.png" if epi_output_ok else None,
        "raw_output_sha256": sha256(EPI_IMAGE) if epi_output_ok else None,
        "transcription_path": "analysis/experiment06/epi_suite/celecoxib_epiw_summary_transcription.txt" if epi_output_ok else None,
        "transcription_sha256": sha256(EPI_OUTPUT) if epi_output_ok else None,
        "reason": "GUI extraction and installation completed without a displayed security warning or administrator prompt; no new antivirus scan was performed. setup.exe was recorded as NotSigned. EPI summary was captured. The observed GUI says EPI v4.10, so it is recorded as observed rather than relabeled v4.11. Only KOWWIN log Kow and the MPBPWIN outputs shown in the summary were collected. Water solubility was not calculated.",
        "manual_action": None,
    }

    pi = {
        "status": "installed_cli_verified_no_model_call",
        "package": "@earendil-works/pi-coding-agent",
        "version": "1.10.0",
        "npm_integrity": "sha512-9300XHCA+1ZeRH8QeDhA2JVKhDhRAtyUZ5/goIzDMy0dfmNH+K4/wtLZczrSy10KyULW3c2a6E8XLmHqr6rArg==",
        "prefix_relative_to_workspace": "environments/experiment06-node-prefix",
        "node_version": "v24.18.0",
        "npm_version": "11.16.0",
        "install_scripts": "disabled with --ignore-scripts",
        "version_exit_code": 0,
        "help_exit_code": 0,
        "model_call": False,
    }
    feynman = {
        "status": "installed_version_verified_help_timeout_no_model_call",
        "package": "@companion-ai/feynman",
        "version": "0.5.83",
        "npm_integrity": "sha512-+DVxb0beIH4wPLf97P0mIpRYGKUHE9xxcja8TEewaFYmTm04OhxewqXCzoZoMg8rtcuOo5bnCC22fqw9aZhr7A==",
        "prefix_relative_to_workspace": "environments/experiment06-node-prefix",
        "node_version": "v24.18.0",
        "install_scripts": "disabled with --ignore-scripts",
        "version_exit_code": 0,
        "help_exit_code": None,
        "help_result": "did not return during the CLI check; the process was interrupted; no retry",
        "model_call": False,
    }

    e06 = {
        "format": "experiment06-results-v1",
        "experiment_id": "experiment06",
        "target": "Celecoxib",
        "inchikey": TARGET_INCHIKEY,
        "parent_run_id": RUN_ID,
        "parent_source_run": "Experiment01 integrated run",
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "workspace_relative_run_path": f"runs/{RUN_ID}",
        "repository_parent_commit": "a7bde2b46139389edfc8dff547136eb0afa5ca88",
        "environment": {
            "os": "Windows 11 Home 10.0.26300",
            "cpu": "Intel Core Ultra 5 226V",
            "gpu": "Intel Arc 130V; CUDA unavailable",
            "ram_total_gib_approx": 15.54,
            "c_drive_free_gib_after": round(free_bytes / (1024**3), 2),
            "experiment06_node_prefix_bytes": directory_bytes(PREFIX),
            "experiment06_npm_cache_bytes": directory_bytes(NPM_CACHE),
            "episuite_extract_directory_bytes": directory_bytes(EPI_EXTRACT),
            "python": platform.python_version(),
            "new_python_environment": False,
            "new_data_or_model_downloads": False,
        },
        "discovery_studio": ds,
        "epi_suite": epi,
        "harnesses": {"pi": pi, "feynman": feynman, "same_model_comparison": "not_run; shared model entitlement/cost/quota not verified; preserve Solar Pro 4 budget"},
        "prior_experiments_reused": ["Experiment01 path/conditions", "Experiment02 yield review and MOPAC", "Experiment03 MOPAC retries and reaction review", "Experiment04 source audit", "Experiment05 USPTO/DRFP audit"],
        "prior_inference_repeated": False,
        "solar_pro4_called": False,
        "final_report_written": False,
        "outstanding": ["Optional: run additional EPI property modules such as water solubility if needed", "Capture complete centered Discovery Studio structure figure or use the existing RDKit image without claiming it is DS output", "Optional same-model harness comparison only after cost/quota confirmation"],
    }
    write_json(OUT / "experiment06_results.json", e06)
    write_json(OUT / "environment_capture.json", {"platform": e06["environment"], "python_executable": sys.executable, "generated_utc": e06["created_utc"]})

    statuses = [
        ["Discovery Studio 2025 Client", "PARTIAL", "launch/SDF/3D CPK view observed; captured framing incomplete; no computation or accessibility analysis"],
        ["EPA EPI Suite GUI", "INFERENCE_VERIFIED_PARTIAL", "EPI v4.10 window; KOWWIN v1.68 and MPBPWIN v1.43 outputs captured; water solubility not calculated"],
        ["Pi coding agent", "CLI_VERIFIED", "1.10.0 version and help returned exit 0; no model call"],
        ["Feynman", "PARTIAL", "0.5.83 version returned; help did not return; no model call"],
        ["Solar Pro 4", "NOT_CALLED", "cost/quota not verified; report call preserved"],
        ["Yield-BERT/DRFP target yield", "NULL", "Experiment05 scope/scaler/evaluation limitations retained"],
    ]
    with (OUT / "model_status.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["model_or_program", "status", "reason"])
        writer.writerows(statuses)

    manifest["experiment06_followup"] = {
        "status": "partial_laptop_followup",
        "report": "analysis/experiment06/EXPERIMENT06_REPORT.md",
        "results": "analysis/experiment06/experiment06_results.json",
        "discovery_studio": ds["status"],
        "epi_suite": epi["status"],
        "pi": pi["status"],
        "feynman": feynman["status"],
        "prior_inference_repeated": False,
        "solar_pro4_called": False,
        "final_report_written": False,
    }
    write_json(manifest_path, manifest)

    supplementary = results.setdefault("supplementary_analyses", {})
    supplementary["discovery_studio"] = {"status": ds["status"], "raw_path": "analysis/experiment06/experiment06_results.json", "image": ds["image"]["path"], "calculations": [], "limitation": ds["image"]["limitation"]}
    supplementary["episuite"] = {
        "status": epi["status"],
        "raw_path": "analysis/experiment06/experiment06_results.json",
        "report_path": "analysis/experiment06/epi_suite/celecoxib_epiw_summary_transcription.txt",
        "figure_paths": ["analysis/experiment06/epi_suite/celecoxib_epiw_summary_original.png"],
        "predictions": epi["predicted_properties"],
    }
    supplementary["experiment06_harnesses"] = {"status": "partial_cli_only_no_model_comparison", "raw_path": "analysis/experiment06/experiment06_results.json"}
    supplementary["experiment06"] = {
        "status": "partial_laptop_followup",
        "raw_path": "analysis/experiment06/experiment06_results.json",
        "report_path": "analysis/experiment06/EXPERIMENT06_REPORT.md",
        "figure_paths": [ds["image"]["path"]],
    }
    write_json(result_path, results)

    bundle["manifest"] = manifest
    bundle["results"] = results
    bundle.setdefault("experiment_followups", {})["experiment06"] = manifest["experiment06_followup"]
    bundle["followup_instruction"] = "Experiment06 supplements Discovery Studio/EPI/harness status; read analysis/experiment06/EXPERIMENT06_REPORT.md and experiment06_results.json. Existing AI inference is not repeated."
    evidence = bundle.setdefault("evidence", [])
    known_paths = {item.get("path") for item in evidence if isinstance(item, dict)}
    for path in (
        "analysis/experiment06/EXPERIMENT06_REPORT.md",
        "analysis/experiment06/experiment06_results.json",
        "analysis/experiment06/model_status.csv",
        "analysis/experiment06/figures/discovery_studio_2025_cpk_view_evidence.png",
    ):
        if path not in known_paths:
            evidence.append({"path": path, "evidence_type": "experiment06_followup"})
    bundle["note"] = "Readiness checks provenance, structure identity, file links and report coverage; it does not establish chemical validity, model-domain suitability or experimental success. Experiment06 optional software/harness work may remain partial."
    write_json(bundle_path, bundle)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
