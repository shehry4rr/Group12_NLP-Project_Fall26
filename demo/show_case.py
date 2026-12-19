"""Meeting demo: follow one patient through the study, from saved results only (no model calls).

Usage: python3 demo/show_case.py test:108161     (run from the repository root)
"""
import json
import sys
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "runs"
ORDER = ["clinical", "patient", "rewrite", "normalized", "roman_urdu"]

case = sys.argv[1] if len(sys.argv) > 1 else "test:108161"
texts = [t for f in ("main/prepared.json", "roman-urdu/prepared.json")
         for t in json.loads((P / f).read_text()) if t["case_id"] == case]
answers = [
    r for f in ("main/diagnoses.json", "openai-extension/diagnoses.json", "roman-urdu/diagnoses.json")
    for r in json.loads((P / f).read_text()) if r["case_id"] == case
]
if not texts or not answers:
    sys.exit(f"No saved case called {case!r}. Try test:108161 or test:28567.")

print(f"CASE {case}   correct answer (hidden from the models): {answers[0]['reference']}\n")
for t in sorted(texts, key=lambda t: (ORDER.index(t["condition"]), t["variant"])):
    print(f"--- {t['condition'].upper()} text, version {t['variant']} ---")
    print(t["text"][:500] + (" ..." if len(t["text"]) > 500 else ""))
    for r in sorted(answers, key=lambda r: r["model"]):
        if (r["condition"], r["variant"]) == (t["condition"], t["variant"]):
            top3 = r.get("output", {}).get("diagnoses", [])
            mark = "RIGHT" if r["top1"] else ("in top 3" if r["top3"] else "wrong")
            print(f"   {r['model']:<18} -> {top3}  [{mark}]")
    print()
