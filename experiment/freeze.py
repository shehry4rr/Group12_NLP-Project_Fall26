"""Create and verify a protocol fingerprint before any held-out diagnosis calls."""

import argparse
import hashlib
import json
from pathlib import Path

FILES = [
    "experiment/prompts.py",
    "experiment/pilot.py",
    "experiment/backend.py",
    "experiment/data.py",
    "data/private/manifest.json",
    "reports/meaning-audit/review-audited.csv",
]


def fingerprint() -> dict:
    return {p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in FILES}


def verify_freeze(path: Path) -> None:
    protocol = json.loads(path.read_text())
    if protocol["fingerprints"] != fingerprint():
        raise ValueError(
            "Protocol code/data changed after freeze. Do not silently continue test runs."
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--validation", type=Path, default=Path("runs/validation-v2"))
    parser.add_argument("--out", type=Path, default=Path("reports/frozen-protocol.json"))
    args = parser.parse_args()
    quality = json.loads((args.validation / "quality-summary.json").read_text())
    if quality["attempted"] < 20 or quality["accepted"] / quality["attempted"] < 0.8:
        raise ValueError(
            "Validation gate: require 20 cases and at least 80% equivalence/style acceptance"
        )
    args.out.write_text(
        json.dumps(
            {
                "fingerprints": fingerprint(),
                "validation_quality": quality,
                "audit_type": "LLM-assisted; user approved proceeding",
                "models": ["claude-sonnet-5-5", "claude-opus-5-5"],
                "access": "subscription CLI only",
                "test_attempted": 200,
                "repairs": 2,
                "reject_before_diagnosis": True,
                "limitations": [
                    "same provider",
                    "no independent human per-row verdicts",
                    "source ambiguities preserved literally",
                    "synthetic patient language",
                ],
            },
            indent=2,
        )
    )
    print("Protocol frozen:", args.out)


if __name__ == "__main__":
    main()
