"""Export class metrics and observable error patterns; no clinical root causes inferred."""

import argparse
import csv
import json
import random
from collections import defaultdict
from pathlib import Path


def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    with path.open("w") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    args = parser.parse_args()
    rows = json.loads((args.run / "diagnoses.json").read_text())
    analysis = json.loads((args.run / "analysis.json").read_text())
    options = json.loads(Path("data/private/manifest.json").read_text())["options"]
    out = Path("reports/main-tables")
    out.mkdir(exist_ok=True)
    write_csv(out / "metrics.csv", analysis["summary"]["results"])
    classes = []
    for model in sorted({r["model"] for r in rows}):
        for condition in ["clinical", "patient", "rewrite", "normalized"]:
            selected = [r for r in rows if r["model"] == model and r["condition"] == condition]
            for label in options:
                tp = fp = fn = 0
                for row in selected:
                    pred = row["output"]["diagnoses"][0] if row["valid"] else None
                    tp += int(pred == label and row["reference"] == label)
                    fp += int(pred == label and row["reference"] != label)
                    fn += int(pred != label and row["reference"] == label)
                classes.append(
                    {
                        "model": model,
                        "condition": condition,
                        "label": label,
                        "response_support": tp + fn,
                        "patient_support": len(
                            {r["case_id"] for r in selected if r["reference"] == label}
                        ),
                        "precision": tp / (tp + fp) if tp + fp else 0,
                        "recall": tp / (tp + fn) if tp + fn else 0,
                        "f1": 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else 0,
                    }
                )
    write_csv(out / "class-metrics.csv", classes)
    by_case = defaultdict(list)
    for row in rows:
        by_case[row["case_id"]].append(row)
    errors = [c for c, entries in by_case.items() if any(not r["top1"] for r in entries)]
    chosen = random.Random(418).sample(sorted(errors), min(30, len(errors)))
    categorized = []
    text = "# Observable error review\n\n"
    text += f"{len(chosen)} randomly sampled patients with at least one top-1 failure. "
    text += "These are output-pattern categories, not inferred clinical reasoning mechanisms.\n\n"
    counts = defaultdict(int)
    for case_id in chosen:
        entries = by_case[case_id]
        text += f"## {case_id}\n\nReference: {entries[0]['reference']}.\n\n"
        for row in entries:
            if row["top1"]:
                continue
            category = (
                "format failure"
                if not row["valid"]
                else (
                    "ranking failure: reference retained in top three"
                    if row["top3"]
                    else "reference missing from top three"
                )
            )
            counts[category] += 1
            categorized.append(
                {
                    "case_id": case_id,
                    "model": row["model"],
                    "condition": row["condition"],
                    "variant": row["variant"],
                    "reference": row["reference"],
                    "prediction": json.dumps(row.get("output", {})),
                    "category": category,
                }
            )
            text += f"- {row['model']}, {row['condition']} variant {row['variant']}: {category}. "
            text += json.dumps(row.get("output", {})) + "\n"
        text += "\n"
    text += (
        "## Category counts within this review sample\n\n"
        + json.dumps(dict(counts), indent=2)
        + "\n"
    )
    text += "\nRaw source facts and complete descriptions remain in data/private and runs/main/prepared.json. "
    text += "Any claim about factual omissions must be supported by the separate fidelity audit, not guessed from a wrong label.\n"
    Path("reports/error-review.md").write_text(text)
    write_csv(out / "reviewed-error-patterns.csv", categorized)
    print("Exported class metrics and reviewed", len(chosen), "error patients")


if __name__ == "__main__":
    main()
