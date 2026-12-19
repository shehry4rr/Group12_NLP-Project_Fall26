"""Post-inference model-assisted fidelity audit; never filters diagnostic outcomes."""

import argparse
import json
from pathlib import Path

from experiment.pilot import CHECKER, parallel


def valid_partition(judgment: dict, expected: set[str]) -> bool:
    if not all(
        isinstance(judgment.get(k), list) and all(isinstance(x, str) for x in judgment[k])
        for k in ["added_facts", "issues"]
    ):
        return False
    groups = [judgment.get(k) for k in ["preserved_ids", "changed_ids", "missing_ids"]]
    if not all(
        isinstance(group, list) and all(isinstance(x, str) for x in group) for group in groups
    ):
        return False
    combined = [x for group in groups for x in group]
    return len(combined) == len(set(combined)) and set(combined) == expected


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("--workers", type=int, default=3)
    args = parser.parse_args()
    protocol = json.loads((args.run / "protocol.json").read_text())
    sources = {
        c["case_id"]: c
        for c in json.loads(Path(f"data/private/{protocol['split']}-inputs.json").read_text())
    }
    grouped = {}
    for row in json.loads((args.run / "prepared.json").read_text()):
        if row["condition"] in ["rewrite", "normalized"]:
            grouped.setdefault(row["case_id"], {})[f"{row['condition']}{row['variant']}"] = row[
                "text"
            ]
    jobs = []
    for case_id, descriptions in grouped.items():
        prompt = (
            "Post-processing factual audit, not diagnosis. Compare every text against the canonical "
            "source facts. Do not use tools, do not infer undocumented codes/units/scales, do not "
            "correct source mistranslations. Preserve OR/AND scope, timing, side and uncertainty. "
            "For each named text return an object with preserved_ids, changed_ids, missing_ids "
            "(lists partitioning ALL source finding IDs plus age and sex, exactly once); "
            "added_facts (list of genuinely unsupported new findings) and issues (list). "
            "A finding with any changed list member counts as changed, not preserved. "
            'Output JSON {"texts": {name: judgment,...}}. Source: '
            + json.dumps(sources[case_id])
            + "\nTexts: "
            + json.dumps(descriptions)
        )
        jobs.append({"stage": "fidelity", "case_id": case_id, "model": CHECKER, "prompt": prompt})
    results = parallel(jobs, args.run / "fidelity-calls", args.workers)
    (args.run / "fidelity.json").write_text(json.dumps(results, indent=2))
    totals = {
        k: {
            "preserved": 0,
            "changed": 0,
            "missing": 0,
            "added": 0,
            "valid_judgments": 0,
            "invalid_judgments": 0,
        }
        for k in ["rewrite", "normalized"]
    }
    for result in results:
        expected = {f["id"] for f in sources[result["case_id"]]["facts"]} | {"age", "sex"}
        for name in grouped[result["case_id"]]:
            condition = "normalized" if name.startswith("normalized") else "rewrite"
            count = totals[condition]
            judgment = result.get("output", {}).get("texts", {}).get(name, {})
            if result["status"] != "ok" or not valid_partition(judgment, expected):
                count["invalid_judgments"] += 1
                continue
            count["valid_judgments"] += 1
            for column, field in [
                ("preserved", "preserved_ids"),
                ("changed", "changed_ids"),
                ("missing", "missing_ids"),
                ("added", "added_facts"),
            ]:
                count[column] += len(judgment.get(field, []))
    for count in totals.values():
        tp = count["preserved"]
        fn = count["changed"] + count["missing"]
        fp = count["changed"] + count["added"]
        count["model_judged_fact_f1"] = 2 * tp / (2 * tp + fn + fp) if 2 * tp + fn + fp else None
    (args.run / "fidelity-summary.json").write_text(
        json.dumps(
            {
                "method": "LLM-assisted per-recorded-finding group fidelity; not human ground truth",
                "totals": totals,
                "does_not_filter_diagnostics": True,
            },
            indent=2,
        )
    )
    print(json.dumps(totals, indent=2))


if __name__ == "__main__":
    main()
