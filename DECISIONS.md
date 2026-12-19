# Decisions

## 2026-11-06 — Progress package and an open follow-up phase

**Context:** Hassan will present the completed four-model baseline at the progress
milestone and wants to discuss a stronger follow-up before the final project submission.
He approved a local report, deck, preparation guide, evidence archive and future-work note.

**Decision:** Deliver `output/NLP_Progress_Meeting_Package.zip` and the editable contents
under `output/progress-meeting/`. Describe the experiments as a completed baseline phase;
the whole course project remains open. No follow-up experiment is selected or run.

**Alternatives considered:** Calling this the final course submission would obscure the
remaining presentation/report and the requested extension. Starting more inference now
would precede feedback on the question. Instead, discuss graded language disturbances,
a checked source-derived structured reference, and the more demanding Roman Urdu option.

**Tradeoff accepted:** The readable package is short; its complete raw evidence makes the
ZIP larger. Only the report/meeting are confirmed requirements. Exact remaining dates,
progress format and upload route were not found in the checked course Slack announcements.

## 2026-11-06 — Approved OpenAI extension on the original cohort

**Context:** Hassan requested smaller OpenAI comparisons and approved GPT-6 Luna
(`gpt-6-luna`) and GPT-6.1 Sol (`gpt-6.1-sol`). Subscription-only access remains required.

**Decision:** Add 2786 calls using the same 199 patients, 1393 prepared texts and
diagnostic prompts, with medium reasoning for both models. Preserve the original
Claude run and freeze; save a separate extension protocol. This extension was selected
after viewing the original test results and must be described that way.

**Alternatives considered:** Paid APIs were rejected by the user. Ordinary desktop
CLI defaults exposed tools. Disabling all available leaf tools plus the code-mode
host in standalone Codex 0.166.0 leaves a wrapper whose execution fails closed.
Both models attempted that wrapper in a harmless probe; the CLI logged the disabled
host error. Local hooks did not produce a callback log and are not relied upon.

**Tradeoff accepted:** CLI scaffolding differs across providers; requested model IDs
are recorded, but Codex JSONL does not independently expose the actual routed model.
No model-size parameter counts or guaranteed weaker performance are assumed.

### Transport-parser amendment during the extension

The CLI emitted reconnect notices and an automatic WebSocket-to-HTTPS fallback before
12 completed answers. The initial strict parser stopped on those notices. It was
amended to accept only those explicit transport messages while still requiring the
isolation notice and a single completed answer. All 12 first answers were recovered
from saved logs, without new inference. Original records and before/after source
hashes are retained in `runs/openai-extension/protocol-amendment.json` and `calls/attempts/`.
Concurrency changed from 4 to 12, then resumed at 8 after brief recovery at 4; transitions
are recorded separately. Scientific inputs, scoring and model settings remain fixed.

## 2026-11-05: execution starts

- Hassan authorized planning, implementation and experiment execution. He explicitly
  selected subscription-only access and no paid APIs.
- Keep the submitted fixed-evidence design and its four conditions; do not run the
  full Zypher system. Code and context documents may change; the submission PDF does not.
- Use development-only pilots before testing. The planned semantic audit remains a
  gate for final claims; no automatic acceptance is labelled human validation.
- First pilot uses exact Claude Sonnet/Opus 5.5 identifiers with safe mode, no tools,
  no MCP, no persistence, and fresh process directories. This is CLI-mediated inference.
- Codex was excluded from this pilot: the first probe still exposed orchestration
  functions and a later call failed due to model capacity. Isolation is unresolved.
- Official archives use extensionless patient table members; decoding handles that.
  Missing findings stay unknown rather than being turned into negative symptoms.

## 2026-11-05: audited sheet received and continuation authorized

- User supplied/confirmed `reports/meaning-audit/review-audited.csv` and authorized moving
  forward. Its 40 rows match the source descriptions/facts. The audit labels itself
  LLM-assisted (Opus 5.5): 24 PASS, 10 FAIL, 6 UNCERTAIN. Human verdict fields are blank.
- Retain that provenance. User approval to continue is not a claim that failed rows passed
  or that every row received an independent human review.
- Revise generation on validation cases to preserve OR/AND scope, timing and literal
  unknown codes; require everyday-language style checks. Allow two pre-diagnostic repair
  rounds, then exclude unresolved cases as matched patients with reasons reported.
- Freeze source/code/model settings before held-out work. Both chosen diagnostic models
  remain same-provider Claude variants. Access remains subscription-only; no paid APIs.
