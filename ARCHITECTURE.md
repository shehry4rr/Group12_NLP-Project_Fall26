# Architecture

The new experiment implementation is under `experiment/`. The submitted proposal and
old handoff archive are unchanged. The runner supports validation and held-out evaluation. Held-out access requires
a matching frozen protocol; the main evaluation is complete after audit follow-up (200 attempted, 199 evaluated).

| Part | Responsibility |
|---|---|
| `experiment/data.py` | Decode recorded evidence; stratified reservoir samples; source hashes; separate input and label records. |
| `experiment/backend.py` | Subscription-only Claude CLI, empty tools/MCP, safe mode, ephemeral process directories, raw logs and cache. |
| `experiment/pilot.py` | Generate clinical/lay variants, independent model screen, rewrites/normalization, diagnostic calls, scoring checkpoints. |
| `experiment/analyze.py` | Grouped paired bootstrap, F1, error export and readable result report. |
| `tests/test_core.py` | Missing-value, multi-choice, archive, JSON and patient-grouping checks. |

Data flows from official local archives into ignored `data/private/`. The runner reads
only validation inputs for model prompts. Labels are read by the Python scorer and never
serialized to model inputs. The CLI process runs in a fresh empty directory without
built-in tools or MCP. Generated/preprocessed variants are shared between diagnostic
models. Raw responses and scored records are in ignored `runs/`, summaries in `reports/`.

Models used in the first pilot: claude-sonnet-5-5 and claude-opus-5-5. This is
same-provider exploratory evidence, not independent-provider replication. No paid API
credentials are used. Source dataset is outside the project, currently at
`/Users/hassanahmed/Desktop/dataset`; `--dataset` makes it configurable.

Shared prompt version 2.0-audit-repair is in `experiment/prompts.py`;
`experiment/freeze.py` fingerprints code, data manifest and the supplied audited CSV.
`experiment/fidelity.py` audits preprocessing after inference without filtering outcomes.
The original 40-row audit remains LLM-assisted; see `reports/audit-followup.md`.

Final summaries: reports/results-summary.md and reports/main-results.md.
Tables: reports/main-tables/. Figures: reports/figures/main-*.

The approved OpenAI extension uses `experiment/openai_backend.py` and
`experiment/openai_extension.py`. Its separate frozen protocol, cached responses and
progress live in `runs/openai-extension/`. It reuses the original 1393 texts and
diagnostic prompts; scoring labels are loaded only after inference completes.
Leaf tools are disabled and the remaining code-mode wrapper has a disabled execution
host, verified with both models. Original Claude artifacts are preserved. See the
extension progress file for current execution state.
