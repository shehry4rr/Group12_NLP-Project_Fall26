"""Analyze paired predictions, retaining invalid responses in accuracy denominators."""

import argparse
import csv
import json
import random
from collections import defaultdict
from pathlib import Path


def paired_interval(left: dict, right: dict, seed: int = 73) -> dict:
    ids = sorted(set(left) & set(right))
    if not ids:
        return {"patients": 0}
    differences = [right[c] - left[c] for c in ids]
    rng = random.Random(seed)
    draws = sorted(sum(rng.choices(differences, k=len(ids))) / len(ids) for _ in range(2000))
    return {
        "patients": len(ids),
        "change_pp": round(100 * sum(differences) / len(ids), 2),
        "ci95_pp": [round(100 * draws[49], 2), round(100 * draws[1949], 2)],
    }


def macro_f1(rows: list[dict], options: list[str]) -> float:
    scores = []
    for label in options:
        tp = fp = fn = 0
        for row in rows:
            predicted = row.get("output", {}).get("diagnoses", [])
            top = predicted[0] if row["valid"] else None
            tp += int(top == label and row["reference"] == label)
            fp += int(top == label and row["reference"] != label)
            fn += int(top != label and row["reference"] == label)
        scores.append(2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else 0)
    return sum(scores) / len(scores)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    args = parser.parse_args()
    rows = json.loads((args.run / "diagnoses.json").read_text())
    summary = json.loads((args.run / "summary.json").read_text())
    protocol = json.loads((args.run / "protocol.json").read_text())
    options = json.loads(Path("data/private/manifest.json").read_text())["options"]
    table = [
        "| Model | Condition | Patients | Responses | Top-1 | Top-3 | Invalid |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for result in summary["results"]:
        table.append(
            f"| {result['model']} | {result['condition']} | {result['patients']} | "
            f"{result['responses']} | {result['top1_pct']}% | {result['top3_pct']}% | "
            f"{result['invalid']} |"
        )
    contrasts = {}
    for model in protocol["models"]:
        outcomes = {}
        for condition in ["clinical", "patient", "rewrite", "normalized"]:
            bucket = defaultdict(list)
            selected = [r for r in rows if r["model"] == model and r["condition"] == condition]
            for row in selected:
                bucket[row["case_id"]].append(row["top1"])
            outcomes[condition] = {c: sum(v) / len(v) for c, v in bucket.items()}
            for result in summary["results"]:
                if result["model"] == model and result["condition"] == condition:
                    result["macro_f1_all_49"] = round(macro_f1(selected, options), 4)
        for left, right in [
            ("clinical", "patient"),
            ("patient", "rewrite"),
            ("patient", "normalized"),
            ("rewrite", "normalized"),
        ]:
            contrasts[f"{model}: {right} minus {left}"] = paired_interval(
                outcomes[left], outcomes[right]
            )
    expected_rows = summary["checker_accepted_patients"] * 7 * len(protocol["models"])
    if len(rows) != expected_rows:
        raise ValueError(f"Unmatched evaluation rows: {len(rows)} != {expected_rows}")
    consistency = {}
    for model in protocol["models"]:
        grouped = defaultdict(list)
        for row in rows:
            if row["model"] == model and row["condition"] == "patient":
                grouped[row["case_id"]].append(row)
        consistency[model] = {
            "patients": len(grouped),
            "same_valid_top1": sum(
                len(pair) == 2
                and all(r["valid"] for r in pair)
                and pair[0]["output"]["diagnoses"][0] == pair[1]["output"]["diagnoses"][0]
                for pair in grouped.values()
            ),
        }
    calls = [json.loads(p.read_text()) for p in (args.run / "calls").glob("*.json")]
    counts = {
        "completed_calls": len(calls),
        "failed_calls": sum(r["status"] != "ok" for r in calls),
        "aggregate_call_seconds": round(sum(r["seconds"] for r in calls), 1),
        "estimated_list_price_usd_NOT_charged_api_spend": round(
            sum(r.get("estimated_list_price_usd") or 0 for r in calls), 4
        ),
    }
    output = {
        "summary": summary,
        "paired_contrasts": contrasts,
        "usage": counts,
        "consistency": consistency,
    }
    (args.run / "analysis.json").write_text(json.dumps(output, indent=2))
    with (args.run / "errors.csv").open("w") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "case_id",
                "model",
                "condition",
                "variant",
                "reference",
                "prediction",
                "valid",
                "category",
            ]
        )
        for row in rows:
            if not row["top1"]:
                writer.writerow(
                    [row[k] for k in ["case_id", "model", "condition", "variant", "reference"]]
                    + [json.dumps(row.get("output")), row["valid"], "TO_REVIEW"]
                )
    held_out = protocol["split"] == "test"
    report = (
        "# " + ("Held-out evaluation results" if held_out else "Validation pilot results") + "\n\n"
    )
    report += (
        f"Attempted {summary['requested_patients']} {protocol['split']} patients; "
        f"{summary['checker_accepted_patients']} passed the pre-diagnostic equivalence/style screen. "
        f"Evaluated {len(rows)} matched diagnostic responses.\n\n"
    )
    report += "\n".join(table) + "\n\n## Paired changes\n\n"
    for label, value in contrasts.items():
        report += f"- {label}: {value}\n"
    report += "\n## Macro-F1 (all 49 labels)\n\n"
    for result in summary["results"]:
        report += f"- {result['model']} / {result['condition']}: {result['macro_f1_all_49']}\n"
    report += (
        "\n## Patient-paraphrase consistency\n\n```json\n"
        + json.dumps(consistency, indent=2)
        + "\n```\n"
    )
    report += (
        "\n## Interpretation limits\n\n"
        "- Disease-stratified synthetic benchmark evaluation does not estimate natural clinical accuracy.\n"
        "- Both models are Claude variants, not independent-provider replication.\n"
        "- The supplied audit is LLM-assisted, with user authorization to proceed; no independent human per-row verdicts are claimed.\n"
        "- Failed factual/style checks are excluded before diagnostic outcomes are known; report exclusions and class coverage.\n"
        "- Preprocessing and diagnosis failures count as failures, not silently removed responses.\n"
        "- Raw ambiguous metadata and synthetic patient-style text limit realism.\n"
        "- Bootstrap intervals resample patients; degenerate intervals do not prove a true effect of exactly zero.\n"
        "- No paid API credentials were used; CLI dollar estimates are list-price equivalents, not charges.\n"
    )
    report += "\n## Usage\n\n```json\n" + json.dumps(counts, indent=2) + "\n```\n"
    target = Path("reports/main-results.md" if held_out else "reports/pilot-results.md")
    target.write_text(report)
    print(report)


if __name__ == "__main__":
    main()
