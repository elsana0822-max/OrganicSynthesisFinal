"""Build report-ready DRFP figures from retained Experiment05 metrics only.

The original Experiment05 images are preserved. These derived figures live in
Experiment08's report-assets folder and do not rerun fingerprinting or fitting.
"""
from __future__ import annotations

import json
from pathlib import Path


RUN_ID = "celecoxib-20261214-experiment01-askcos-local"


def generate_report_figures(repo_root: Path | None = None) -> dict[str, Path]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    repo = (repo_root or Path(__file__).resolve().parents[1]).resolve()
    run = repo / "runs" / RUN_ID
    experiment05 = run / "analysis" / "experiment05"
    out = run / "analysis" / "experiment08" / "figures"
    out.mkdir(parents=True, exist_ok=True)
    metrics = json.loads((experiment05 / "drfp_rf_metrics.json").read_text(encoding="utf-8"))
    audit = json.loads((experiment05 / "uspto_yield_audit.json").read_text(encoding="utf-8"))
    domain = json.loads((experiment05 / "drfp_domain_summary.json").read_text(encoding="utf-8"))

    plt.rcParams.update({"font.size": 9, "figure.dpi": 160})
    performance = out / "drfp_performance_report.png"
    fig, ax = plt.subplots(figsize=(8.4, 5.2))
    labels = ["MAE", "RMSE"]
    model = [metrics["test"]["MAE_percentage_points"], metrics["test"]["RMSE_percentage_points"]]
    baseline = [metrics["baseline_test"]["MAE_percentage_points"], metrics["baseline_test"]["RMSE_percentage_points"]]
    x = [0, 1]
    width = 0.34
    bars_a = ax.bar([i - width / 2 for i in x], model, width, label="DRFP Random Forest", color="#3274a1")
    bars_b = ax.bar([i + width / 2 for i in x], baseline, width, label="Training-mean baseline", color="#e1812c")
    ax.bar_label(bars_a, fmt="%.2f", padding=3, fontsize=8)
    ax.bar_label(bars_b, fmt="%.2f", padding=3, fontsize=8)
    ax.set_xticks(x, labels)
    ax.set_ylabel("Error (yield percentage points)")
    ax.set_ylim(0, max(model + baseline) * 1.24)
    ax.set_title("Experiment05 exploratory internal holdout (train split only; seed 42)", pad=18)
    ax.grid(axis="y", alpha=0.22)
    ax.set_axisbelow(True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.02), ncol=2, frameon=False)
    fig.subplots_adjust(top=0.78, bottom=0.24, left=0.12, right=0.98)
    fig.text(0.5, 0.105,
             f"R²: Random Forest {metrics['test']['R2']:.4f}; baseline {metrics['baseline_test']['R2']:.4f}",
             ha="center", fontsize=8.5)
    fig.text(0.5, 0.045,
             "Official train/validation/test splits duplicate reaction-label records; official split metrics were not used.",
             ha="center", fontsize=7.5)
    fig.savefig(performance, dpi=220, facecolor="white")
    plt.close(fig)

    support = out / "drfp_domain_report.png"
    counts = audit["class_screens"]
    similarities = domain["target_domain"]
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.3))
    count_values = [counts["claisen"]["train"], counts["pyrazole_cyclocondensation"]["train"]]
    count_bars = axes[0].bar(["Claisen-like", "Pyrazole-like"], count_values, color=["#3274a1", "#e1812c"])
    axes[0].bar_label(count_bars, padding=3)
    axes[0].set_ylabel("Coarse train-split candidate rows")
    axes[0].set_title("Reaction-family support")
    axes[0].tick_params(axis="x", labelrotation=12)
    axes[0].grid(axis="y", alpha=0.22)
    axes[0].set_axisbelow(True)
    sim_values = [similarities["S01"]["max_similarity"], similarities["S02"]["max_similarity"]]
    sim_bars = axes[1].bar(["S01", "S02"], sim_values, color=["#3274a1", "#e1812c"])
    axes[1].bar_label(sim_bars, labels=[f"{v:.3f}" for v in sim_values], padding=3)
    axes[1].set_ylim(0, 1)
    axes[1].set_ylabel("Maximum DRFP Tanimoto similarity")
    axes[1].set_title("Nearest-neighbor support")
    axes[1].grid(axis="y", alpha=0.22)
    axes[1].set_axisbelow(True)
    fig.suptitle("Target domain support — not yield predictions", y=0.99)
    fig.text(0.5, 0.015, "Reaction-family counts use coarse SMARTS screens; similarity is not calibration evidence.",
             ha="center", fontsize=7.5)
    fig.tight_layout(rect=(0, 0.07, 1, 0.94))
    fig.savefig(support, dpi=220, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    return {"drfp_performance": performance, "drfp_domain": support}


if __name__ == "__main__":
    for name, path in generate_report_figures().items():
        print(f"{name}: {path}")
