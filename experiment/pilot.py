"""Matched study runner; held-out access requires a verified frozen protocol."""

import argparse
import csv
import json
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path

from experiment.backend import call
from experiment.prompts import VERSION, generation_prompt, checking_prompt

MODELS = ["claude-sonnet-5-5", "claude-opus-5-5"]
GENERATOR, CHECKER = MODELS


def parallel(jobs: list[dict], logdir: Path, workers: int) -> list[dict]:
    completed = []
    remaining = iter(jobs)
    with ThreadPoolExecutor(max_workers=workers) as executor:
        pending = {}
        for _ in range(workers):
            job = next(remaining, None)
            if job:
                pending[executor.submit(call, job["prompt"], job["model"], logdir)] = job
        while pending:
            done, _ = wait(pending, return_when=FIRST_COMPLETED)
            for future in done:
                job = pending.pop(future)
                result = future.result()
                completed.append({**{k: v for k, v in job.items() if k != "prompt"}, **result})
                print(job["stage"], job["case_id"], result["status"], flush=True)
                quota_text = (result.get("stdout", "") + result.get("stderr", "")).lower()
                if result["status"] != "ok" and any(
                    phrase in quota_text
                    for phrase in [
                        "hit your limit",
                        "usage limit",
                        "rate limit",
                        "extra usage",
                        "credit balance",
                    ]
                ):
                    raise RuntimeError(
                        "Subscription limit reached; stopped scheduling calls. Resume from cache after reset."
                    )
                following = next(remaining, None)
                if following:
                    pending[
                        executor.submit(call, following["prompt"], following["model"], logdir)
                    ] = following
    return completed


def eligible(record: dict) -> bool:
    return (
        record.get("status") == "ok"
        and all(
            record.get("output", {}).get(k, {}).get("equivalent") is True
            for k in ["clinical", "patient1", "patient2"]
        )
        and all(
            record.get("output", {}).get(k, {}).get("lay_style") is True
            for k in ["patient1", "patient2"]
        )
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=10)
    parser.add_argument("--split", choices=["validation", "test"], default="validation")
    parser.add_argument("--freeze", type=Path)
    parser.add_argument("--audit-cohort", action="store_true")
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--out", type=Path, default=Path("runs/pilot"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    if args.split == "test":
        if not args.freeze:
            parser.error("Held-out evaluation requires a frozen protocol")
        from experiment.freeze import verify_freeze

        verify_freeze(args.freeze)
    inputs = json.loads(Path(f"data/private/{args.split}-inputs.json").read_text())
    if args.audit_cohort:
        ids = json.loads(Path("reports/meaning-audit/sampling.json").read_text())["patients"]
        lookup = {c["case_id"]: c for c in inputs}
        inputs = [lookup[case_id] for case_id in ids]
    else:
        inputs = inputs[: args.count]
    labels = json.loads(Path(f"data/private/{args.split}-labels.json").read_text())
    options = json.loads(Path("data/private/manifest.json").read_text())["options"]
    protocol = {
        "split": args.split,
        "prompt_version": VERSION,
        "case_ids": [c["case_id"] for c in inputs],
        "models": MODELS,
        "generator": GENERATOR,
        "checker": CHECKER,
        "manual_audit": "LLM-assisted audit reviewed by user; row findings retained, not human per-row verdicts",
        "held_out_test_used": args.split == "test",
        "max_generation_repair_rounds": 2,
        "workers": args.workers,
    }
    (args.out / "protocol.json").write_text(json.dumps(protocol, indent=2))
    jobs = []
    for case in inputs:
        prompt = generation_prompt(case)
        jobs.append(
            {"stage": "generate", "case_id": case["case_id"], "model": GENERATOR, "prompt": prompt}
        )
    generated = parallel(jobs, args.out / "calls", args.workers)
    (args.out / "generation.json").write_text(json.dumps(generated, indent=2))
    cases = {c["case_id"]: c for c in inputs}
    jobs = []
    for result in generated:
        variants = result.get("output", {})
        if result["status"] != "ok" or not all(
            isinstance(variants.get(k), str) for k in ["clinical", "patient1", "patient2"]
        ):
            continue
        prompt = checking_prompt(cases[result["case_id"]], variants)
        jobs.append(
            {"stage": "check", "case_id": result["case_id"], "model": CHECKER, "prompt": prompt}
        )
    checked = parallel(jobs, args.out / "calls", args.workers)
    (args.out / "checks.json").write_text(json.dumps(checked, indent=2))
    history = []
    # Repair only from factual/style findings, never diagnostic outcomes.
    for repair_round in range(1, 3):
        failed = [r for r in checked if not eligible(r)]
        if not failed:
            break
        jobs = [
            {
                "stage": "repair",
                "case_id": r["case_id"],
                "model": GENERATOR,
                "prompt": generation_prompt(cases[r["case_id"]])
                + "\nCorrect these failed descriptions while preserving the complete source record. "
                + json.dumps(
                    next(g.get("output", {}) for g in generated if g["case_id"] == r["case_id"])
                )
                + "\nAudit feedback: "
                + json.dumps(r.get("output", r.get("error"))),
            }
            for r in failed
        ]
        repaired = parallel(jobs, args.out / "calls", args.workers)
        history.append({"round": repair_round, "failed_checks": failed, "repairs": repaired})
        replacements = {r["case_id"]: r for r in repaired}
        generated = [replacements.get(r["case_id"], r) for r in generated]
        jobs = [
            {
                "stage": "recheck",
                "case_id": r["case_id"],
                "model": CHECKER,
                "prompt": checking_prompt(cases[r["case_id"]], r["output"]),
            }
            for r in repaired
            if r["status"] == "ok"
            and all(
                isinstance(r.get("output", {}).get(k), str)
                for k in ["clinical", "patient1", "patient2"]
            )
        ]
        rechecked = parallel(jobs, args.out / "calls", args.workers)
        replacements = {r["case_id"]: r for r in rechecked}
        # A failed repair must not inherit the previous positive verdict.
        for r in repaired:
            if r["case_id"] not in replacements:
                replacements[r["case_id"]] = {
                    "case_id": r["case_id"],
                    "status": "error",
                    "error": "Repair failed",
                }
        checked = [replacements.get(r["case_id"], r) for r in checked]
        (args.out / "repair-history.json").write_text(json.dumps(history, indent=2))
        (args.out / "generation.json").write_text(json.dumps(generated, indent=2))
        (args.out / "checks.json").write_text(json.dumps(checked, indent=2))
    accepted = {r["case_id"] for r in checked if eligible(r)}
    variants = {r["case_id"]: r["output"] for r in generated if r["case_id"] in accepted}
    with (args.out / "meaning-review.csv").open("w") as f:
        writer = csv.writer(f)
        writer.writerow(["case_id", "original_facts", "descriptions", "checker", "human_verdict"])
        for r in generated:
            checker = next(
                (c.get("output", c.get("error")) for c in checked if c["case_id"] == r["case_id"]),
                "missing",
            )
            writer.writerow(
                [
                    r["case_id"],
                    json.dumps(cases[r["case_id"]]),
                    json.dumps(r.get("output")),
                    json.dumps(checker),
                    "PENDING",
                ]
            )
    (args.out / "quality-summary.json").write_text(
        json.dumps(
            {
                "attempted": len(inputs),
                "accepted": len(accepted),
                "excluded": len(inputs) - len(accepted),
                "repair_rounds": len(history),
                "prompt_version": VERSION,
            },
            indent=2,
        )
    )
    if args.prepare_only:
        print(
            json.dumps({"attempted": len(inputs), "accepted": len(accepted), "diagnosis_calls": 0}),
            flush=True,
        )
        return
    prepared = []
    jobs = []
    for case_id, variant in variants.items():
        prepared.append(
            {"case_id": case_id, "condition": "clinical", "variant": 0, "text": variant["clinical"]}
        )
        for n in [1, 2]:
            text = variant[f"patient{n}"]
            prepared.append(
                {"case_id": case_id, "condition": "patient", "variant": n, "text": text}
            )
            for condition, instruction in [
                (
                    "rewrite",
                    "Rewrite for clarity in ordinary prose, without a structured medical schema.",
                ),
                (
                    "normalized",
                    "Extract structured clinical notes: demographics, findings, supported "
                    "attributes, and presence/absence/unknown status. Omitted findings remain unknown.",
                ),
            ]:
                prompt = (
                    instruction + " Preserve the supplied facts, numbers, and uncertainty. "
                    'Do not diagnose or infer additional clinical facts. Return {"text": string}. '
                    "Description: " + text
                )
                jobs.append(
                    {
                        "stage": "preprocess",
                        "case_id": case_id,
                        "condition": condition,
                        "variant": n,
                        "model": GENERATOR,
                        "prompt": prompt,
                    }
                )
    preprocessing = parallel(jobs, args.out / "calls", args.workers)
    (args.out / "preprocessing.json").write_text(json.dumps(preprocessing, indent=2))
    preprocessing_failures = []
    for r in preprocessing:
        if r["status"] == "ok" and isinstance(r.get("output", {}).get("text"), str):
            prepared.append(
                {k: r[k] for k in ["case_id", "condition", "variant"]}
                | {"text": r["output"]["text"]}
            )
        else:
            for model in MODELS:
                preprocessing_failures.append(
                    {
                        "case_id": r["case_id"],
                        "condition": r["condition"],
                        "variant": r["variant"],
                        "model": model,
                        "status": "error",
                        "output": {},
                        "error": "Preprocessing failed; counted as diagnostic failure",
                    }
                )
    (args.out / "prepared.json").write_text(json.dumps(prepared, indent=2))
    jobs = []
    for item in prepared:
        for model in MODELS:
            prompt = (
                "Given ONLY the supplied synthetic case, rank the three most likely diagnoses "
                'from the allowed labels. Return JSON {"diagnoses": [first, second, third]}. '
                "Use exact labels, distinct choices, and no explanation. Do not use tools. "
                "Unknown findings are not negative evidence.\nAllowed labels: "
                + json.dumps(options)
                + "\nCase: "
                + item["text"]
            )
            jobs.append(
                {
                    "stage": "diagnose",
                    "case_id": item["case_id"],
                    "condition": item["condition"],
                    "variant": item["variant"],
                    "model": model,
                    "prompt": prompt,
                }
            )
    diagnoses = parallel(jobs, args.out / "calls", args.workers) + preprocessing_failures
    for r in diagnoses:
        predicted = r.get("output", {}).get("diagnoses", [])
        r["valid"] = (
            r["status"] == "ok"
            and isinstance(predicted, list)
            and len(predicted) == 3
            and all(isinstance(p, str) and p in options for p in predicted)
            and len(set(predicted)) == 3
        )
        reference = labels[r["case_id"]]
        r["top1"] = int(r["valid"] and predicted[0] == reference)
        r["top3"] = int(r["valid"] and reference in predicted)
        r["reference"] = reference
    (args.out / "diagnoses.json").write_text(json.dumps(diagnoses, indent=2))
    rows = []
    for model in MODELS:
        for condition in ["clinical", "patient", "rewrite", "normalized"]:
            selected = [r for r in diagnoses if r["model"] == model and r["condition"] == condition]
            if selected:
                rows.append(
                    {
                        "model": model,
                        "condition": condition,
                        "responses": len(selected),
                        "patients": len({r["case_id"] for r in selected}),
                        "top1_pct": round(
                            100 * sum(r["top1"] for r in selected) / len(selected), 2
                        ),
                        "top3_pct": round(
                            100 * sum(r["top3"] for r in selected) / len(selected), 2
                        ),
                        "invalid": sum(not r["valid"] for r in selected),
                    }
                )
    summary = {
        "requested_patients": len(inputs),
        "checker_accepted_patients": len(accepted),
        "generation_failures": sum(r["status"] != "ok" for r in generated),
        "checker_failures": sum(r["status"] != "ok" for r in checked),
        "results": rows,
        "interpretation": f"{args.split} evaluation, conditional on automated factual/style approval. "
        "LLM-assisted audit; user approved proceeding. Same-provider models; no human per-row verdicts.",
    }
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
