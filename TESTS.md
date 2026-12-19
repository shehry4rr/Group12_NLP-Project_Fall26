# Verification

## Commands executed

```bash
.venv/bin/ruff check experiment tests
.venv/bin/pytest -q
.venv/bin/python -m experiment.data --dataset /Users/hassanahmed/Desktop/dataset
.venv/bin/python -m experiment.pilot --count 10 --workers 3
.venv/bin/python -m experiment.analyze runs/pilot
```

The test suite currently reports 13 passed. Lint reports `All checks passed!`.
Data preparation completed: 50 validation and 200 test cases, each covering all 49
reference diseases, with disjoint case IDs and no identical visible fact records across
selected splits. No diagnoses/differentials occur in the serialized input records.

The pilot command writes stage checkpoints and a review CSV. Read `reports/pilot-results.md`
for actual outcomes after it completes; successful code tests do not establish semantic
validity or medical accuracy. The main held-out run is complete. All 2786 unique response keys, expected condition
denominators, reference labels and saved accuracy values were recomputed and verified.

## Final-study checks and limitations

- The supplied 40-row audit is LLM-assisted, accepted by the user for continuation.
  Its failures were repaired on validation; it must not be described as independent human validation.
- Freeze prompts, model/access settings, seed, exclusions, and parse rules before test runs.
- Review normalization errors and 20-50 diagnostic failures.
- Complete provider replication or disclose the same-provider limitation explicitly.
- Final matched scoring and patient-level intervals are complete. Fidelity audit covered
  all 796 preprocessing outputs; two structurally invalid judgments were reported.

Legacy handoff archive integrity checks are documented inside that archive. They are
separate from the new experiment's implementation tests.

## OpenAI extension checks (2026-11-06)

- Final `pytest -q`: `13 passed in 0.10s`; lint: `All checks passed!`.
- Both requested models passed a subscription-only JSON-format preflight.
- Both attempted the remaining JavaScript wrapper in separate isolation probes;
  the CLI logged `code-mode host is disabled`. No patient cases were used in probes.
- Tests reject missing isolation notices, tool attempts and unexpected CLI events.
- A completed malformed response is cached as a failure and never retried for a better answer.
- Original prompt/text agreement: 2786 jobs, 199 patients; 199/398 condition denominators.
- Freeze verified before starting the extension. Completion and diagnostic results
  are not established by these checks; inspect the extension outputs separately.
- Recovered-transport test permits explicit reconnect/fallback notices followed by
  one final answer. Twelve first completed responses were recovered from saved logs,
  with no additional inference. Their original records and amendment hashes remain saved.
- Extension complete: 2786 new responses; 5572 across all four requested models.
  Raw answers were reparsed, all unique jobs and original patient/prompt/reference
  matches checked, and scoring recomputed. Four Luna ranked lists were invalid and
  remained failures; every new response parsed as JSON.
- `reports/openai-verification.json` records the passed checks and artifact hashes.
  Accuracy and paired-interval figures were rendered and visually checked.
