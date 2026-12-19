# Audit follow-up and main-run status

The user authorized proceeding with `meaning-audit/review-audited.csv`. The file's
40 input rows match the original facts/descriptions. It is explicitly an LLM-assisted
Opus 5.5 audit, with 24 PASS, 10 FAIL and 6 UNCERTAIN verdicts. Blank human-review
columns were not filled or relabelled. Original files remain unchanged.

Validation corrections addressed changed disjunctions, dropped time alternatives,
unsupported interpretations of raw codes and numeric values, rash/swelling follow-up
presuppositions, silent source typo repairs, and unexplained medical jargon.

The same 20 validation patients were regenerated and independently rechecked with
prompt version 2.0-audit-repair. Fourteen passed initially. After one repair round,
all 20 passed the automated equivalence/style screen. Those decisions remain model
judgments, not independent human validation.

The frozen protocol is `frozen-protocol.json`. It records source/code hashes,
validation quality, exact models, two repair rounds maximum, and exclusion before
diagnosis. The main command is:

```bash
.venv/bin/python -m experiment.pilot --split test --count 200 \
  --freeze reports/frozen-protocol.json --out runs/main --workers 3
```

The main run is in progress. A failed generation is an explicit exclusion, not an
evaluated patient. The final report must state attempted patients, accepted patients,
class coverage and exclusion reasons. Preprocessing/diagnostic failures count against
the evaluated condition's accuracy; they must not disappear from its denominator.

All inference uses subscription CLI access with tools/MCP disabled and fresh process
directories. There is no independent-provider replication or paid API access. The
original validation pilot report is retained separately and must not be labelled as
held-out results. Main outcomes are not known until `runs/main/summary.json` exists.
