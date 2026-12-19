"""Exploratory paired sensitivity excluding raw/default source-field ambiguities.

This does not change primary predictions, exclusions, or the conservative audit.
"""

import json
from pathlib import Path

from experiment.fidelity import valid_partition


def main() -> None:
    source = {
        r["case_id"]: r for r in json.loads(Path("data/private/test-inputs.json").read_text())
    }
    metadata = json.loads(
        Path("/Users/hassanahmed/Desktop/dataset/release_evidences.json").read_text()
    )
    audits = json.loads(Path("runs/main/fidelity.json").read_text())
    totals = {
        k: {"preserved": 0, "changed": 0, "missing": 0, "added": 0}
        for k in ["rewrite", "normalized"]
    }
    pairs = 0
    removed_groups = 0
    for audit in audits:
        case = source[audit["case_id"]]
        expected = {r["id"] for r in case["facts"]} | {"age", "sex"}
        ambiguous = set()
        for fact in case["facts"]:
            if fact["type"] == "B":
                continue
            meta = metadata[fact["id"]]
            default = meta.get("default_value")
            decoded = meta.get("value_meaning", {}).get(str(default), default)
            if isinstance(decoded, dict):
                decoded = decoded.get("en", default)
            values = [str(v) for v in fact["value"]]
            if any(
                v in ["N", "Y", "NA", "palace"] or (default is not None and v == str(decoded))
                for v in values
            ):
                ambiguous.add(fact["id"])
        for variant in [1, 2]:
            judgments = {
                k: audit.get("output", {}).get("texts", {}).get(f"{k}{variant}", {}) for k in totals
            }
            if audit["status"] != "ok" or not all(
                valid_partition(j, expected) for j in judgments.values()
            ):
                continue
            pairs += 1
            removed_groups += len(ambiguous)
            for condition, j in judgments.items():
                for column, field in [
                    ("preserved", "preserved_ids"),
                    ("changed", "changed_ids"),
                    ("missing", "missing_ids"),
                ]:
                    totals[condition][column] += len(set(j[field]) - ambiguous)
                # Unanchored added-fact flags are retained, not silently excused.
                totals[condition]["added"] += len(j["added_facts"])
    for count in totals.values():
        tp = count["preserved"]
        fn = count["changed"] + count["missing"]
        fp = count["changed"] + count["added"]
        count["model_judged_fact_f1"] = 2 * tp / (2 * tp + fn + fp)
    output = {
        "analysis_type": "post-hoc exploratory sensitivity; not primary",
        "matched_patient_variant_pairs": pairs,
        "removed_source_field_instances_per_condition": removed_groups,
        "rule": "Exclude categorical/multichoice source groups with N/Y/NA/palace or documented default values; keep age/sex and all explicit positive binary findings. Keep added-fact flags.",
        "primary_diagnostics_unchanged": True,
        "totals": totals,
        "documentation": "https://github.com/mila-iqia/ddxplus/blob/main/README.md#evidence-description",
    }
    Path("runs/main/fidelity-sensitivity.json").write_text(json.dumps(output, indent=2))
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
