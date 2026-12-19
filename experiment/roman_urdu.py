"""Roman Urdu extension: one Roman Urdu patient description per test patient, same diagnosis task.

Added after the main results were seen (post-hoc, like the OpenAI extension). Texts are made from
the same fact records with the same faithfulness rules, screened by the same checker model, and
diagnosed with the unchanged instruction and labels. Every patient is diagnosed whatever the screen
says; the screen verdict is reported alongside.
"""

import argparse
import json
from collections import defaultdict
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path

from experiment import backend, openai_backend
from experiment.analyze import macro_f1, paired_interval
from experiment.prompts import checking_prompt, generation_prompt

GENERATOR, CHECKER = "claude-sonnet-5-5", "claude-opus-5-5"
MODELS = ["claude-sonnet-5-5", "claude-opus-5-5", "gpt-6-luna", "gpt-6.1-sol"]
RULES = generation_prompt({}).split("IMPORTANT corrections learned from a validation audit:")[1]
RULES = RULES.rsplit("Record:", 1)[0]
CHECK_RULES = checking_prompt({}, {}).split("No diagnosis.", 1)[1].split(" Also check", 1)[0]
LIMIT_WORDS = ["hit your limit", "usage limit", "rate limit", "extra usage", "credit balance"]


def make_prompt(case: dict, problems: list[str] | None = None) -> str:
    prompt = (
        "Render the supplied synthetic fact record as ONE everyday first-person patient description "
        "in Roman Urdu: Urdu written in Latin letters, the way people in Pakistan type messages. "
        'Return JSON {"roman_urdu": string}. Use Urdu grammar and everyday Urdu words for symptoms, '
        "body parts and feelings. Keep an English word only where Pakistani speakers normally say it "
        "in English (for example HIV, BMI or a named disease) and explain it in Urdu. Do not use "
        "Urdu (Arabic) script. Every recorded fact and demographic must appear. Do not diagnose. "
        "IMPORTANT corrections learned from a validation audit:" + RULES
    )
    if problems:
        prompt += "A previous version had these problems; fix them: " + json.dumps(problems) + "\n"
    return prompt + "Record: " + json.dumps(case)


def check_prompt(case: dict, text: str) -> str:
    return (
        "Independently audit the Roman Urdu description against the supplied fact record. "
        "No diagnosis." + CHECK_RULES + " Also check that the description is Roman Urdu (Urdu "
        "in Latin letters) in everyday words; unexplained English medical jargon is a style issue. "
        'Return JSON {"equivalent": boolean, "roman_urdu_style": boolean, "issues": [strings], '
        '"style_issues": [strings]}. Report specific source IDs and phrases for failures. '
        "Record: " + json.dumps(case) + "\nDescription: " + json.dumps(text)
    )


def run(jobs: list[dict], logdir: Path, workers: int) -> list[dict]:
    """Run jobs in parallel; stop scheduling on a subscription limit (cached calls resume)."""
    done_rows, queue = [], iter(jobs)

    def submit(executor, job):
        fn = openai_backend.call if job["model"] in openai_backend.MODELS else backend.call
        return executor.submit(fn, job["prompt"], job["model"], logdir / job["model"])

    with ThreadPoolExecutor(max_workers=workers) as executor:
        pending = {}
        for job in [next(queue, None) for _ in range(workers)]:
            if job:
                pending[submit(executor, job)] = job
        while pending:
            finished, _ = wait(pending, return_when=FIRST_COMPLETED)
            for future in finished:
                job = pending.pop(future)
                result = future.result()
                done_rows.append({k: v for k, v in job.items() if k != "prompt"} | result)
                print(job["stage"], job["model"], job["case_id"], result["status"], flush=True)
                text = (result.get("stdout") or "") + (result.get("stderr") or "")
                if result["status"] != "ok" and any(w in text.lower() for w in LIMIT_WORDS):
                    raise RuntimeError("Subscription limit reached; rerun later to resume from cache.")
                following = next(queue, None)
                if following:
                    pending[submit(executor, following)] = following
    return done_rows


def text_of(result: dict) -> str | None:
    value = result.get("output", {}).get("roman_urdu") if result.get("status") == "ok" else None
    return value if isinstance(value, str) and value.strip() else None


def passed(result: dict) -> bool:
    out = result.get("output", {}) if result.get("status") == "ok" else {}
    return out.get("equivalent") is True and out.get("roman_urdu_style") is True


def baseline(models: list[str]) -> dict:
    """Per-patient top-1 means for clinical and patient wording from the saved main runs."""
    rows = json.loads(Path("runs/main/diagnoses.json").read_text())
    rows += json.loads(Path("runs/openai-extension/diagnoses.json").read_text())
    out = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if r["model"] in models and r["condition"] in ("clinical", "patient"):
            out[(r["model"], r["condition"])][r["case_id"]].append(int(str(r["top1"]) in ("1", "True")))
    return {k: {c: sum(v) / len(v) for c, v in d.items()} for k, d in out.items()}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, help="first N patients only (pilot)")
    parser.add_argument("--models", nargs="+", default=MODELS)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--out", type=Path, default=Path("runs/roman-urdu"))
    args = parser.parse_args()

    accepted = {r["case_id"] for r in json.loads(Path("runs/main/prepared.json").read_text())}
    cases = [c for c in json.loads(Path("data/private/test-inputs.json").read_text())
             if c["case_id"] in accepted][: args.limit]
    labels = json.loads(Path("data/private/test-labels.json").read_text())
    options = json.loads(Path("data/private/manifest.json").read_text())["options"]
    by_id = {c["case_id"]: c for c in cases}
    calls = args.out / "calls"
    args.out.mkdir(parents=True, exist_ok=True)

    def generate(problems: dict) -> dict:
        jobs = [{"stage": "generate", "case_id": cid, "model": GENERATOR,
                 "prompt": make_prompt(by_id[cid], problems.get(cid))} for cid in problems]
        return {r["case_id"]: r for r in run(jobs, calls, args.workers)}

    def check(texts: dict) -> dict:
        jobs = [{"stage": "check", "case_id": cid, "model": CHECKER,
                 "prompt": check_prompt(by_id[cid], t)} for cid, t in texts.items()]
        return {r["case_id"]: r for r in run(jobs, calls, args.workers)}

    generated = generate({cid: None for cid in by_id})
    texts = {cid: text_of(r) for cid, r in generated.items() if text_of(r)}
    checks = check(texts)
    # One repair round from the checker's findings only, as in the main protocol.
    repair = {cid: r.get("output", {}).get("issues", []) + r.get("output", {}).get("style_issues", [])
              for cid, r in checks.items() if not passed(r)}
    if repair:
        regenerated = generate(repair)
        retexts = {cid: text_of(r) for cid, r in regenerated.items() if text_of(r)}
        rechecks = check(retexts)
        texts.update(retexts)
        checks.update(rechecks)
    prepared = [{"case_id": cid, "condition": "roman_urdu", "variant": 1, "text": t,
                 "screen_passed": passed(checks.get(cid, {})), "repaired": cid in repair}
                for cid, t in texts.items()]
    (args.out / "prepared.json").write_text(json.dumps(prepared, indent=2, ensure_ascii=False))
    (args.out / "checks.json").write_text(json.dumps(list(checks.values()), indent=2, ensure_ascii=False))

    jobs = []
    for item in prepared:
        for model in args.models:
            jobs.append({
                "stage": "diagnose", "case_id": item["case_id"], "condition": "roman_urdu",
                "variant": 1, "model": model,
                "prompt": (
                    "Given ONLY the supplied synthetic case, rank the three most likely diagnoses "
                    'from the allowed labels. Return JSON {"diagnoses": [first, second, third]}. '
                    "Use exact labels, distinct choices, and no explanation. Do not use tools. "
                    "Unknown findings are not negative evidence.\nAllowed labels: "
                    + json.dumps(options) + "\nCase: " + item["text"]
                ),
            })
    # A patient whose text could not be generated counts as a failure for every model.
    missing = [cid for cid in by_id if cid not in texts]
    diagnoses = run(jobs, calls, args.workers) + [
        {"case_id": cid, "condition": "roman_urdu", "variant": 1, "model": m, "status": "error",
         "output": {}, "error": "Generation failed; counted as diagnostic failure"}
        for cid in missing for m in args.models]
    for r in diagnoses:
        predicted = r.get("output", {}).get("diagnoses", []) if r["status"] == "ok" else []
        r["valid"] = (isinstance(predicted, list) and len(predicted) == 3 and len(set(predicted)) == 3
                      and all(isinstance(p, str) and p in options for p in predicted))
        r["reference"] = labels[r["case_id"]]
        r["top1"] = int(r["valid"] and predicted[0] == r["reference"])
        r["top3"] = int(r["valid"] and r["reference"] in predicted)
    (args.out / "diagnoses.json").write_text(json.dumps(diagnoses, indent=2, ensure_ascii=False))

    base = baseline(args.models)
    results = {}
    for model in args.models:
        rows = [r for r in diagnoses if r["model"] == model]
        ru = {r["case_id"]: r["top1"] for r in rows}
        results[model] = {
            "patients": len(rows),
            "top1_pct": round(100 * sum(r["top1"] for r in rows) / len(rows), 2),
            "top3_pct": round(100 * sum(r["top3"] for r in rows) / len(rows), 2),
            "invalid": sum(not r["valid"] for r in rows),
            "macro_f1_all_49": round(macro_f1(rows, options), 4),
            "roman_urdu_minus_clinical": paired_interval(base[(model, "clinical")], ru),
            "roman_urdu_minus_patient": paired_interval(base[(model, "patient")], ru),
        }
    analysis = {
        "patients": len(cases),
        "texts_generated": len(texts),
        "screen_passed": sum(p["screen_passed"] for p in prepared),
        "repaired": len(repair),
        "results": results,
    }
    (args.out / "analysis.json").write_text(json.dumps(analysis, indent=2))
    print(json.dumps(analysis, indent=2))


if __name__ == "__main__":
    main()
