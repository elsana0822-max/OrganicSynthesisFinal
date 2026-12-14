#!/usr/bin/env python3
"""Validate Experiment04 evidence status and approval gates without model calls."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "runs" / "celecoxib-20261214-experiment01-askcos-local"
ANALYSIS = RUN / "analysis" / "experiment04"


def load(name: str):
    return json.loads((ANALYSIS / name).read_text(encoding="utf-8"))


def main() -> int:
    audit = load("source_audit.json")
    queue = load("approval_queue.json")
    env = load("environment_harness_status.json")
    checks = {
        "target_is_celecoxib": "celecoxib" in RUN.name,
        "yieldbert_keeps_null_for_both_steps": all(
            v is None
            for v in audit["yield_bert"]["accepted_ai_yield_percent"].values()
        ),
        "yieldbert_inverse_transform_not_claimed": not audit["yield_bert"]["inverse_transform_performed"],
        "drfp_buchwald_model_is_ood": audit["existing_drfp_regressor"]["status"] == "OUT_OF_DOMAIN_FOR_TARGET_STEPS",
        "candidate_parquet_size_and_splits_consistent": (
            sum(x["bytes"] for x in audit["candidate_drpf_training_data"]["files"])
            == audit["candidate_drpf_training_data"]["download_bytes_total"]
            and sum(audit["candidate_drpf_training_data"]["rows_each_split"] for _ in range(3))
            == audit["candidate_drpf_training_data"]["rows_total"]
        ),
        "candidate_dataset_not_downloaded_or_trained": (
            not audit["candidate_drpf_training_data"]["downloaded"]
            and not audit["candidate_drpf_training_data"]["model_trained"]
        ),
        "all_new_software_approval_gated": all(
            not item.get("downloaded", False) and not item.get("installed", False)
            for item in queue["items"]
            if item["id"] in {
                "epa_epi_suite_411",
                "biovia_discovery_studio_visualizer",
                "pi_and_feynman_npm_install",
            }
        ),
        "no_paid_or_quota_api_call": not env["program_presence"]["opencode"]["api_call_made"],
        "pi_feynman_absence_recorded": (
            not env["program_presence"]["pi"]["installed"]
            and not env["program_presence"]["feynman"]["installed"]
        ),
        "minimum_free_space_met": env["free_space_gib"] >= env["project_minimum_free_space_gib"],
        "mopac_bz_not_executed": env["safety"]["mopac_bz_executions"] == 0,
        "existing_ai_yields_remain_null": all(
            v is None
            for v in audit["candidate_drpf_training_data"]["accepted_celecoxib_yield_percent"].values()
        ),
        "literature_values_separate": audit["literature_yields_percent_not_ai"] == {
            "AIZ-R01-S01": 100,
            "AIZ-R01-S02": 90,
        },
    }
    result = {
        "format": "experiment04-validation-v1",
        "checks": checks,
        "all_checks_pass": all(checks.values()),
        "scope": "read-only environment/source and approval-state validation; no AI inference or final report generation",
    }
    output = ANALYSIS / "validation_experiment04.json"
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
