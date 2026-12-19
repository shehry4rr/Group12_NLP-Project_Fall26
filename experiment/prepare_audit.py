"""Prepare 40 randomly selected validation variants for independent factual review."""

import csv
import html
import json
import random
from pathlib import Path

from experiment.pilot import GENERATOR, parallel


def main() -> None:
    pool = json.loads(Path("data/private/validation-inputs.json").read_text())
    selected = random.Random(928).sample(pool, 20)
    jobs = []
    for case in selected:
        prompt = (
            "Create three equivalent English descriptions from this synthetic medical fact record. "
            "Return JSON with exactly the string fields clinical, patient1, patient2. "
            "Clinical uses medical wording; the other two use different natural everyday descriptions. "
            "Preserve EVERY finding, demographic, number and supplied attribute. Listed binary facts "
            "are present; unlisted facts are unknown, not absent. Do not add a diagnosis, cause, "
            "negative finding, measurement unit, timing or severity. Where a numeric scale is "
            "unspecified, preserve the raw value with its question, without interpreting it. "
            "Do not infer facts from combinations of symptoms. Record: " + json.dumps(case)
        )
        jobs.append(
            {
                "stage": "audit-generate",
                "case_id": case["case_id"],
                "model": GENERATOR,
                "prompt": prompt,
            }
        )
    results = parallel(jobs, Path("runs/pilot/calls"), 3)
    out = Path("reports/meaning-audit")
    out.mkdir(exist_ok=True)
    (out / "sampling.json").write_text(
        json.dumps(
            {
                "split": "validation",
                "seed": 928,
                "patients": [c["case_id"] for c in selected],
                "variants_per_patient": 2,
                "review_status": "PENDING independent human audit",
            },
            indent=2,
        )
    )
    rows = []
    cases = {c["case_id"]: c for c in selected}
    for result in results:
        if result["status"] != "ok":
            continue
        for n in [1, 2]:
            rows.append(
                {
                    "case_id": result["case_id"],
                    "variant": n,
                    "facts": json.dumps(cases[result["case_id"]], indent=2),
                    "description": result["output"][f"patient{n}"],
                    "reviewer": "",
                    "verdict": "",
                    "issues": "",
                }
            )
    with (out / "review.csv").open("w") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "case_id",
                "variant",
                "facts",
                "description",
                "reviewer",
                "verdict",
                "issues",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)
    body = '<!doctype html><meta charset="utf-8"><title>Meaning audit</title>'
    body += "<style>body{font:16px/1.6 system-ui;max-width:1100px;margin:40px auto;padding:20px}"
    body += "section{border-top:1px solid #bbb;padding:20px 0}pre{white-space:pre-wrap;background:#f3f5f7;padding:16px}"
    body += ".pair{display:grid;grid-template-columns:1fr 1fr;gap:20px}@media(max-width:700px){.pair{display:block}}</style>"
    body += "<h1>Meaning audit: 40 validation variants</h1><p>Review pending. Compare every fact with the description. "
    body += "Check additions, omissions, either/or findings, numbers, timing, and unknown versus absent. "
    body += "Do not judge diagnostic correctness. Record pass/fail and issues in review.csv. "
    body += "A model-generated description and an LLM approval are not human validation.</p>"
    for row in rows:
        body += (
            "<section><h2>"
            + html.escape(row["case_id"])
            + f' / variant {row["variant"]}</h2><div class="pair">'
        )
        body += (
            "<pre>"
            + html.escape(row["facts"])
            + "</pre><p>"
            + html.escape(row["description"])
            + "</p></div></section>"
        )
    (out / "review.html").write_text(body)
    print("Audit variants prepared:", len(rows), flush=True)


if __name__ == "__main__":
    main()
