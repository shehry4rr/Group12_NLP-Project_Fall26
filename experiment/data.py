"""Decode observed DDxPlus evidence; absent tokens never imply negative findings."""

import ast
import csv
import hashlib
import io
import json
import random
import zipfile
from pathlib import Path
from typing import Any


def decode_facts(row: dict, metadata: dict) -> list[dict]:
    facts = []
    grouped: dict[str, list] = {}
    for token in ast.literal_eval(row["EVIDENCES"]):
        root, _, value = token.partition("_@_")
        if root not in metadata:
            raise ValueError(f"Unknown evidence code: {root}")
        grouped.setdefault(root, []).append(value)
    for root, values in sorted(grouped.items()):
        meta = metadata[root]
        dtype = meta["data_type"]
        decoded = []
        if dtype != "B":
            for value in values:
                if not value:
                    raise ValueError(f"Missing categorical value: {root}")
                meaning = meta.get("value_meaning", {}).get(value, value)
                decoded.append(meaning.get("en", value) if isinstance(meaning, dict) else meaning)
        facts.append(
            {
                "id": root,
                "question": meta["question_en"],
                "type": dtype,
                "value": "present" if dtype == "B" else decoded,
            }
        )
    return facts


def sample_split(path: Path, split: str, count: int, seed: int) -> tuple[list, dict]:
    """Stratified reservoir sampling without retaining every patient in memory."""
    rng = random.Random(seed)
    buckets: dict[str, list] = {}
    seen: dict[str, int] = {}
    with zipfile.ZipFile(path) as archive:
        # The official archive's patient table may have no .csv suffix.
        member = next(
            n for n in archive.namelist() if not n.endswith("/") and not n.startswith("__MACOSX/")
        )
        with archive.open(member) as raw:
            for index, row in enumerate(csv.DictReader(io.TextIOWrapper(raw))):
                label = row["PATHOLOGY"]
                row = {**row, "case_id": f"{split}:{index}"}
                seen[label] = seen.get(label, 0) + 1
                bucket = buckets.setdefault(label, [])
                if len(bucket) < count:
                    bucket.append(row)
                else:
                    position = rng.randrange(seen[label])
                    if position < count:
                        bucket[position] = row
    labels = sorted(buckets)
    rng.shuffle(labels)
    selected = []
    for level in range(count):
        for label in labels:
            if level < len(buckets[label]):
                selected.append(buckets[label][level])
                if len(selected) == count:
                    return selected, seen
    raise ValueError("Not enough cases")


def prepare(dataset: Path, output: Path, seed: int = 20261105) -> dict:
    output.mkdir(parents=True, exist_ok=True)
    metadata = json.loads((dataset / "release_evidences.json").read_text())
    conditions = json.loads((dataset / "release_conditions.json").read_text())
    options = sorted(conditions)
    summary: dict[str, Any] = {"seed": seed, "options": options, "sources": {}, "splits": {}}
    for file in [
        "release_evidences.json",
        "release_conditions.json",
        "release_validate_patients.zip",
        "release_test_patients.zip",
    ]:
        summary["sources"][file] = hashlib.sha256((dataset / file).read_bytes()).hexdigest()
    for split, name, count in [("validation", "validate", 50), ("test", "test", 200)]:
        selected, population = sample_split(
            dataset / f"release_{name}_patients.zip", split, count, seed
        )
        labels = {}
        cases = []
        for row in selected:
            labels[row["case_id"]] = row["PATHOLOGY"]
            if row["PATHOLOGY"] not in options:
                raise ValueError("Unknown reference diagnosis")
            cases.append(
                {
                    "case_id": row["case_id"],
                    "age": int(row["AGE"]),
                    "sex": row["SEX"],
                    "facts": decode_facts(row, metadata),
                }
            )
        (output / f"{split}-inputs.json").write_text(json.dumps(cases, indent=2))
        (output / f"{split}-labels.json").write_text(json.dumps(labels, indent=2))
        summary["splits"][split] = {
            "count": len(cases),
            "population": population,
            "represented_diseases": len(set(labels.values())),
        }
    (output / "manifest.json").write_text(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("data/private"))
    args = parser.parse_args()
    result = prepare(args.dataset, args.output)
    print(
        json.dumps(
            {
                k: {"cases": v["count"], "diseases": v["represented_diseases"]}
                for k, v in result["splits"].items()
            },
            indent=2,
        )
    )
