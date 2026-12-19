"""Resume the frozen post-screening stages without rerunning failed generations.

The frozen runner's post-screening code is executed unchanged, with the saved cohort.
This avoids changing exclusions or issuing generation retries on an operational restart.
"""

import argparse
import ast
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

from experiment import pilot
from experiment.backend import SYSTEM, call as original_call
from experiment.freeze import verify_freeze


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--out", type=Path, default=Path("runs/main"))
    args = parser.parse_args()
    verify_freeze(Path("reports/frozen-protocol.json"))
    protocol = json.loads((args.out / "protocol.json").read_text())
    if protocol["split"] != "test":
        raise ValueError("This resume entrypoint requires the frozen test cohort")

    def preserve_completed_response(prompt: str, model: str, log_dir: Path) -> dict:
        key = hashlib.sha256((SYSTEM + model + prompt).encode()).hexdigest()
        saved = log_dir / f"{key}.json"
        if saved.exists():
            record = json.loads(saved.read_text())
            if record.get("status") == "error":
                try:
                    raw = json.loads(record.get("stdout", ""))
                except ValueError:
                    raw = {}
                # A completed but malformed model answer is a primary outcome.
                # Only genuine service/auth/quota failures may be retried on resume.
                if (
                    raw.get("type") == "result"
                    and not raw.get("is_error")
                    and raw.get("num_turns") == 1
                ):
                    return record
        return original_call(prompt, model, log_dir)

    pilot.call = preserve_completed_response
    checked = json.loads((args.out / "checks.json").read_text())
    generated = json.loads((args.out / "generation.json").read_text())
    accepted = {r["case_id"] for r in checked if pilot.eligible(r)}
    quality = json.loads((args.out / "quality-summary.json").read_text())
    assert len(accepted) == quality["accepted"]
    inputs = json.loads(Path("data/private/test-inputs.json").read_text())
    labels = json.loads(Path("data/private/test-labels.json").read_text())
    options = json.loads(Path("data/private/manifest.json").read_text())["options"]
    variants = {r["case_id"]: r["output"] for r in generated if r["case_id"] in accepted}
    protocol["workers"] = args.workers
    protocol["operational_resume"] = (
        "Post-screening stages only; no generation retries or cohort changes"
    )
    protocol["accepted_cohort_sha256"] = hashlib.sha256(
        json.dumps(sorted(accepted)).encode()
    ).hexdigest()
    (args.out / "protocol.json").write_text(json.dumps(protocol, indent=2))
    # Run only the existing frozen function tail, starting at prepared = [].
    # No prompts, eligibility rules or scoring expressions are reimplemented here.
    tree = ast.parse(Path("experiment/pilot.py").read_text())
    function = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "main")
    start = next(
        i
        for i, n in enumerate(function.body)
        if isinstance(n, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "prepared" for t in n.targets)
    )
    tail = ast.Module(body=function.body[start:], type_ignores=[])
    namespace = {
        **vars(pilot),
        "args": SimpleNamespace(out=args.out, workers=args.workers, split="test"),
        "inputs": inputs,
        "labels": labels,
        "options": options,
        "variants": variants,
        "generated": generated,
        "checked": checked,
        "accepted": accepted,
    }
    print("Resuming accepted patients:", len(accepted), "workers:", args.workers, flush=True)
    exec(compile(tail, "experiment/pilot.py [frozen post-screening stages]", "exec"), namespace)


if __name__ == "__main__":
    main()
