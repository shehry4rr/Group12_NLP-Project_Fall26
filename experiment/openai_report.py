"""Report the added models without changing the original Claude results."""

import json
from collections import defaultdict
from pathlib import Path

from experiment.analyze import macro_f1, paired_interval
from experiment.export_results import write_csv
from experiment.openai_backend import MODELS

RUN = Path("runs/openai-extension")
CONDITIONS = ["clinical", "patient", "rewrite", "normalized"]


def main() -> None:
    rows = json.loads((RUN / "diagnoses.json").read_text())
    summary = json.loads((RUN / "summary.json").read_text())
    options = json.loads(Path("data/private/manifest.json").read_text())["options"]
    assert len(rows) == 2786
    assert len({(r["case_id"], r["model"], r["condition"], r["variant"]) for r in rows}) == 2786
    contrasts, consistency = {}, {}
    for model in MODELS:
        outcomes = {}
        for condition in CONDITIONS:
            selected = [r for r in rows if r["model"] == model and r["condition"] == condition]
            expected = 199 if condition == "clinical" else 398
            assert len(selected) == expected and len({r["case_id"] for r in selected}) == 199
            bucket = defaultdict(list)
            for row in selected:
                bucket[row["case_id"]].append(row["top1"])
            outcomes[condition] = {c: sum(values) / len(values) for c, values in bucket.items()}
            result = next(
                r for r in summary["results"] if r["model"] == model and r["condition"] == condition
            )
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
        pairs = defaultdict(list)
        for row in rows:
            if row["model"] == model and row["condition"] == "patient":
                pairs[row["case_id"]].append(row)
        consistency[model] = {
            "patients": len(pairs),
            "same_valid_top1": sum(
                len(pair) == 2
                and all(r["valid"] for r in pair)
                and pair[0]["output"]["diagnoses"][0] == pair[1]["output"]["diagnoses"][0]
                for pair in pairs.values()
            ),
        }
    calls = [json.loads(p.read_text()) for p in (RUN / "calls").glob("*.json")]
    assert len(calls) == 2786 and all(r["terminal"] for r in calls)
    usage = {
        "unique_calls": len(calls),
        "malformed_json": sum(r["status"] != "ok" for r in calls),
        "connection_fallback_calls": sum(
            "Falling back from WebSockets to HTTPS transport." in r["stdout"] for r in calls
        ),
        "input_tokens": sum(r.get("usage", {}).get("input_tokens", 0) for r in calls),
        "output_tokens": sum(r.get("usage", {}).get("output_tokens", 0) for r in calls),
        "aggregate_call_seconds": round(sum(r["seconds"] for r in calls), 1),
        "wall_span_seconds": round(
            max(r["started_at"] + r["seconds"] for r in calls)
            - min(r["started_at"] for r in calls),
            1,
        ),
    }
    error_patterns = {
        model: dict(
            invalid_ranked_list=sum(r["model"] == model and not r["valid"] for r in rows),
            reference_in_top3=sum(
                r["model"] == model and not r["top1"] and r["top3"] for r in rows
            ),
            reference_outside_top3=sum(
                r["model"] == model and r["valid"] and not r["top3"] for r in rows
            ),
        )
        for model in MODELS
    }
    analysis = {
        "summary": summary,
        "paired_contrasts": contrasts,
        "consistency": consistency,
        "usage": usage,
        "error_patterns": error_patterns,
    }
    (RUN / "analysis.json").write_text(json.dumps(analysis, indent=2))
    original = json.loads(Path("runs/main/analysis.json").read_text())
    combined = original["summary"]["results"] + summary["results"]
    out = Path("reports/openai-tables")
    out.mkdir(exist_ok=True)
    write_csv(out / "metrics.csv", summary["results"])
    write_csv(out / "all-four-models.csv", combined)
    errors = [
        {
            k: r[k]
            for k in ["case_id", "model", "condition", "variant", "reference", "valid", "top3"]
        }
        | {"prediction": json.dumps(r.get("output", {}))}
        for r in rows
        if not r["top1"]
    ]
    write_csv(out / "errors.csv", errors)
    text = "# Four-model comparison\n\n"
    text += (
        "The OpenAI extension reuses the original 199 accepted synthetic patients and 1393 texts. "
    )
    text += "Each model has 199 clinical and 398 responses in each other condition. "
    text += "Invalid answers remain in the denominators.\n\n"
    text += "## What the added models show\n\n"
    text += "Structured notes changed top-1 accuracy by +0.25 percentage points relative to patient wording for both new models. Their nominal paired 95% intervals include zero: Luna [-2.76, 3.27] and Sol [-0.75, 1.26]. Plain rewrites improved each model by 0.75 points, also with intervals including zero. We did not detect a clear preprocessing benefit in either added model.\n\n"
    text += "The patient-wording drop was 1.01 points for Luna and 0.25 points for Sol; both intervals include zero. Luna scored lower overall, but did not show a larger descriptive wording gap than the original models. This does not prove that the conditions are equivalent or that smaller models are universally robust. Opus's original wording gap remains model-specific evidence.\n\n"
    text += "Sol returned the same valid top-1 diagnosis across both patient descriptions for 194/199 patients (97.49%); Luna did so for 177/199 (88.94%). All responses parsed as JSON. Four Luna lists violated the exact-label or distinct-choice rules and were retained as failures; no Sol list was invalid.\n\n"
    text += "## Top-1 accuracy\n\n"
    text += "| Model | Clinical | Patient wording | Plain rewrite | Structured notes |\n"
    text += "|---|---:|---:|---:|---:|\n"
    for model in list(dict.fromkeys(r["model"] for r in combined)):
        values = [
            next(r["top1_pct"] for r in combined if r["model"] == model and r["condition"] == c)
            for c in CONDITIONS
        ]
        text += f"| {model} | " + " | ".join(f"{value:.2f}%" for value in values) + " |\n"
    text += "\n## Added-model paired changes\n\n"
    for label, value in contrasts.items():
        text += f"- {label}: {value['change_pp']:+.2f} percentage points; nominal 95% patient-bootstrap interval {value['ci95_pp']}.\n"
    text += "\n## Detailed added-model metrics\n\n"
    text += "| Model | Condition | Top-3 | Macro-F1 | Invalid |\n|---|---|---:|---:|---:|\n"
    for result in summary["results"]:
        text += f"| {result['model']} | {result['condition']} | {result['top3_pct']}% | {result['macro_f1_all_49']} | {result['invalid']} |\n"
    text += "\n## Scope and limitations\n\n"
    text += "- Added models were chosen after the original Claude results were seen; this is an extension, not an untouched original preregistration.\n"
    text += "- All four conditions, candidate labels, texts and scoring rules remain fixed. There was no outcome-driven prompt tuning or case selection.\n"
    text += "- OpenAI calls used ChatGPT subscription access through standalone Codex 0.166.0, with medium reasoning. Requested model identifiers are recorded; actual backend routing is not independently exposed by its JSONL.\n"
    text += "- Claude used its recorded CLI defaults; reasoning budgets were not matched across providers. Absolute rankings do not isolate parameter count or model size.\n"
    text += "- Leaf tools were disabled; the remaining wrapper failed closed in both model probes. CLI scaffolding differs across providers, so cross-provider differences include access/harness differences.\n"
    text += "- A transport-parser amendment recovered 12 first completed answers from saved logs without new inference; original records and hashes are retained. Parallel-call counts changed operationally, with transitions logged. Total connection-fallback calls are listed below.\n"
    text += "- The same Claude-generated preprocessing was reused for all models; preprocessing fidelity findings still apply.\n"
    text += "- This synthetic, disease-stratified, fixed-evidence evaluation is not clinical validation. Semantic audits are LLM-assisted.\n"
    text += "- Paired intervals resample patients 2000 times with seed 73; no multiple-comparison adjustment is applied.\n"
    text += (
        "- No paid API keys were used. Subscription usage is not a measure of paid API spending.\n"
    )
    text += (
        "\n## Run evidence\n\n```json\n"
        + json.dumps(
            {"usage": usage, "consistency": consistency, "error_patterns": error_patterns}, indent=2
        )
        + "\n```\n"
    )
    Path("reports/four-model-results.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
