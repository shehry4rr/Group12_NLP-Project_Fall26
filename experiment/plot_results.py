"""Export accuracy and paired-difference figures from saved analysis, without model calls."""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("analysis", type=Path)
    parser.add_argument("--prefix", default="main")
    args = parser.parse_args()
    data = json.loads(args.analysis.read_text())
    results = data["summary"]["results"]
    models = list(dict.fromkeys(r["model"] for r in results))
    conditions = ["clinical", "patient", "rewrite", "normalized"]
    names = ["Clinical", "Patient wording", "Plain rewrite", "Structured notes"]
    colors = ["#315A88", "#238375"]
    out = Path("reports/figures")
    out.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 5), layout="constrained")
    for i, model in enumerate(models):
        values = [
            next(r["top1_pct"] for r in results if r["model"] == model and r["condition"] == c)
            for c in conditions
        ]
        bars = ax.bar(np.arange(4) + (i - 0.5) * 0.34, values, 0.34, color=colors[i], label=model)
        ax.bar_label(bars, labels=[f"{v:.1f}%" for v in values], padding=3, fontsize=9)
    ax.set_xticks(np.arange(4), names)
    ax.set_ylim(0, 110)
    ax.set_yticks(range(0, 101, 20))
    ax.set_ylabel("Top-1 accuracy (%)")
    n = data["summary"]["checker_accepted_patients"]
    ax.set_title(f"Matched diagnostic accuracy | {n} patients")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="lower right", fontsize=8)
    for ext in ["png", "svg"]:
        fig.savefig(out / f"{args.prefix}-accuracy.{ext}", dpi=180)
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
    labels = []
    for index, (label, value) in enumerate(data["paired_contrasts"].items()):
        low, high = value["ci95_pp"]
        effect = value["change_pp"]
        color = colors[0 if label.startswith(models[0]) else 1]
        ax.errorbar(
            effect,
            index,
            xerr=[[max(0, effect - low)], [max(0, high - effect)]],
            fmt="o",
            color=color,
            capsize=4,
        )
        labels.append(label.replace("claude-", "").replace("-5-5", " 5.5"))
    ax.axvline(0, color="#999", linewidth=1)
    ax.set_yticks(range(len(labels)), labels, fontsize=8)
    ax.set_xlabel("Accuracy change (percentage points); nominal paired 95% bootstrap interval")
    ax.set_title("Patient-level paired comparisons")
    ax.invert_yaxis()
    ax.spines[["top", "right"]].set_visible(False)
    for ext in ["png", "svg"]:
        fig.savefig(out / f"{args.prefix}-paired-changes.{ext}", dpi=180)
    plt.close(fig)
    print("Figures saved to", out)


if __name__ == "__main__":
    main()
