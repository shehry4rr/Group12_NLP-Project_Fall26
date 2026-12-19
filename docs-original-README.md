# Clinical vs. patient language in LLM diagnosis

A reproducible, subscription-only experiment on fixed DDxPlus evidence. The approved
proposal is `output/pdf/clinical-patient-language-submission.pdf`.

## Setup

Python 3.9+ and a subscription-authenticated Claude CLI are required. Model calls strip
API-key environment variables and run with safe mode, no tools, no MCP servers,
no saved sessions, and an empty temporary working directory. Raw logs preserve the
actual model ID. Available models and tool isolation must be checked before changing
backend settings. This is CLI-mediated inference, not a bare-model API benchmark.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.lock
.venv/bin/python -m experiment.data --dataset /path/to/english-ddxplus
.venv/bin/pytest -q
.venv/bin/ruff check experiment tests
.venv/bin/python -m experiment.pilot --count 10 --workers 3
.venv/bin/python -m experiment.analyze runs/pilot
```

The local dataset used here is `/Users/hassanahmed/Desktop/dataset`. Cohorts and labels
live under ignored `data/private/`. Do not put that directory in the model's workspace.
`runs/` is also ignored: it contains complete responses and evaluator labels after scoring.
Cache keys cover prompt, requested model and system instructions. Successful calls are
reused, so repeating the same pilot does not re-request them. Failed calls can be retried
on an explicit rerun; failures remain recorded in the current checkpoint.

## Outputs

- `data/private/manifest.json`: source SHA-256 hashes, sampling seed, split coverage.
- `runs/pilot/protocol.json`: model roles, validation case IDs and limitations.
- `runs/pilot/generation.json`, `checks.json`, `preprocessing.json`: stage checkpoints.
- `runs/pilot/meaning-review.csv`: original facts, descriptions, automated verdict and
  an empty human-review column. An empty column is not an approved semantic audit.
- `runs/pilot/diagnoses.json`: raw-call references, ranked predictions and scoring.
- `runs/pilot/summary.json`, `analysis.json`, `errors.csv`: quantitative and review outputs.
- `reports/pilot-results.md`: readable results, once the pilot completes.

The runner supports both validation and held-out evaluation. The audit follow-up passed
20 validation patients after one repair round; the main 200-patient run completed under
`reports/frozen-protocol.json`. The original audited sheet remains LLM-assisted and is
not relabelled as a human per-row audit. Read `reports/audit-followup.md` for provenance.
The original diagnostic models are Claude variants. The approved OpenAI extension is
also complete: see `reports/four-model-results.md` for all four models and its limitations.
See `EXECUTION_PLAN.md` for course deliverables and `runs/main/` for main checkpoints.

```bash
.venv/bin/python -m experiment.pilot --split test --count 200 \
  --freeze reports/frozen-protocol.json --out runs/main --workers 3
.venv/bin/python -m experiment.analyze runs/main
.venv/bin/python -m experiment.fidelity runs/main
```

Resume only after checking for a running process; do not launch duplicate evaluators.
Successful cached calls are reused, but failed calls can be re-requested. A subscription
limit stops scheduling new calls. Do not keep retrying before the provider reset.

## Approved OpenAI extension

The extension requests `gpt-6-luna` and `gpt-6.1-sol`, both with medium reasoning,
through ChatGPT subscription authentication. It preserves the original 199 patients,
1393 texts and 2786 model/prompt jobs. It does not regenerate the cases or invoke Zypher.
Codex's reported requested IDs are not independent confirmation of backend routing.

```bash
npm install --prefix tmp/codex-standalone --no-audit --no-fund @openai/codex@0.166.0
tmp/codex-standalone/node_modules/.bin/codex login status
.venv/bin/python -m experiment.openai_extension --freeze-only
.venv/bin/python -m experiment.openai_extension --workers 8
# Only after all calls complete:
.venv/bin/python -m experiment.openai_report
.venv/bin/python -m experiment.plot_results runs/openai-extension/analysis.json --prefix openai
```

Check for a running evaluator before resuming. Completed answers, including malformed
JSON, are retained; service failures without an answer require inspection before retry.
The CLI's explicit reconnect/fallback notices can precede a single completed answer.
A parser amendment and recovery log retain the first such responses without requesting
new answers. Original and amended source hashes are kept separately. Operational
concurrency transitions are also logged.

OpenAI leaf tools are disabled and the remaining wrapper's execution host is disabled.
Both models attempted the wrapper in isolation probes and received the disabled-host
error. Each inference requires that guard notice and rejects runtime tool attempts.
The CLI still contributes scaffolding, so this is a comparison of controlled CLI model
configurations. Reports disclose that model selection followed the original results.

New results: `reports/four-model-results.md`, `reports/openai-tables/`, and
`runs/openai-extension/`. Original Claude reports and the submitted PDF are preserved.
