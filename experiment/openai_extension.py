"""Run approved OpenAI models on the original, unchanged matched text cohort."""

import argparse
import hashlib
import json
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from datetime import datetime, timezone
from pathlib import Path

from experiment.freeze import verify_freeze
from experiment.openai_backend import DISABLED, MODELS, SETTINGS, call

RUN = Path("runs/openai-extension")
SOURCES = [
    "runs/main/prepared.json",
    "runs/main/diagnoses.json",
    "runs/main/protocol.json",
    "reports/frozen-protocol.json",
    "data/private/manifest.json",
    "experiment/openai_backend.py",
    "experiment/openai_extension.py",
    "experiment/codex_probe.py",
]


def fingerprint() -> dict:
    return {p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in SOURCES}


def jobs_from_original() -> list[dict]:
    prepared = json.loads(Path("runs/main/prepared.json").read_text())
    original = json.loads(Path("runs/main/diagnoses.json").read_text())
    lookup = {(r["case_id"], r["condition"], r["variant"]): r["prompt"] for r in original}
    assert len(prepared) == len(lookup) == 1393
    jobs = []
    for item in prepared:
        key = tuple(item[k] for k in ["case_id", "condition", "variant"])
        prompt = lookup[key]
        assert prompt.endswith("\nCase: " + item["text"])
        for model in MODELS:
            jobs.append(
                {k: item[k] for k in ["case_id", "condition", "variant"]}
                | {"model": model, "prompt": prompt}
            )
    return jobs


def score(records: list[dict]) -> dict:
    labels = json.loads(Path("data/private/test-labels.json").read_text())
    options = json.loads(Path("data/private/manifest.json").read_text())["options"]
    for record in records:
        predicted = record.get("output", {}).get("diagnoses", [])
        valid = (
            record["status"] == "ok"
            and isinstance(predicted, list)
            and len(predicted) == 3
            and all(isinstance(p, str) and p in options for p in predicted)
            and len(set(predicted)) == 3
        )
        reference = labels[record["case_id"]]
        record.update(
            valid=valid,
            reference=reference,
            top1=int(valid and predicted[0] == reference),
            top3=int(valid and reference in predicted),
        )
    rows = []
    for model in MODELS:
        for condition in ["clinical", "patient", "rewrite", "normalized"]:
            selected = [r for r in records if r["model"] == model and r["condition"] == condition]
            rows.append(
                {
                    "model": model,
                    "condition": condition,
                    "responses": len(selected),
                    "patients": len({r["case_id"] for r in selected}),
                    "top1_pct": round(100 * sum(r["top1"] for r in selected) / len(selected), 2),
                    "top3_pct": round(100 * sum(r["top3"] for r in selected) / len(selected), 2),
                    "invalid": sum(not r["valid"] for r in selected),
                }
            )
    return {
        "requested_patients": 200,
        "checker_accepted_patients": 199,
        "results": rows,
        "interpretation": "Post-original-study model extension; fixed original texts and scoring. "
        "Requested model IDs recorded; actual backend routing not independently exposed by CLI.",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--freeze-only", action="store_true")
    args = parser.parse_args()
    verify_freeze(Path("reports/frozen-protocol.json"))
    RUN.mkdir(parents=True, exist_ok=True)
    hashes = fingerprint()
    freeze = RUN / "protocol.json"
    if freeze.exists():
        amendment = RUN / "protocol-amendment.json"
        expected = amendment if amendment.exists() else freeze
        assert json.loads(expected.read_text())["sha256"] == hashes, "Extension sources changed"
    else:
        freeze.write_text(
            json.dumps(
                {
                    "split": "test",
                    "models": MODELS,
                    "sha256": hashes,
                    "frozen_at": datetime.now(timezone.utc).isoformat(),
                    "workers": args.workers,
                    "reasoning_effort": "medium",
                    "disabled_features": DISABLED,
                    "settings": SETTINGS,
                    "cohort": "199 original patients; 1393 identical prepared texts",
                    "ordering": "Original prepared text order; Luna then Sol per text",
                    "access": "ChatGPT subscription; standalone Codex CLI 0.166.0",
                    "isolation": "Leaf tools disabled; remaining exec wrapper fails closed, verified both models",
                    "analysis": "Same accuracy/F1 and patient bootstrap as original; no outcome-driven tuning",
                    "extension_timing": "Chosen after seeing original Claude test results",
                },
                indent=2,
            )
        )
    jobs = jobs_from_original()
    if args.freeze_only:
        print(f"Frozen {len(jobs)} calls; original cohort/prompt agreement verified.")
        return
    completed = []
    remaining = iter(jobs)
    # Bounded scheduling lets a quota/service/isolation failure stop further requests.
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        pending = {}
        for _ in range(args.workers):
            job = next(remaining, None)
            if job:
                pending[executor.submit(call, job["prompt"], job["model"], RUN / "calls")] = job
        while pending:
            done, _ = wait(pending, return_when=FIRST_COMPLETED)
            for future in done:
                job = pending.pop(future)
                result = future.result()
                completed.append({**job, **result})
                (RUN / "progress.json").write_text(
                    json.dumps(
                        {
                            "completed": len(completed),
                            "total": len(jobs),
                            "latest_model": job["model"],
                            "latest_status": result["status"],
                        },
                        indent=2,
                    )
                )
                print(len(completed), "/", len(jobs), job["model"], result["status"], flush=True)
                if not result["terminal"]:
                    raise RuntimeError(
                        "Non-answer failure; stopped. Inspect saved call before resuming."
                    )
                following = next(remaining, None)
                if following:
                    pending[
                        executor.submit(
                            call, following["prompt"], following["model"], RUN / "calls"
                        )
                    ] = following
    assert len(completed) == 2786
    summary = score(completed)
    (RUN / "diagnoses.json").write_text(json.dumps(completed, indent=2))
    (RUN / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
