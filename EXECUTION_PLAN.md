# Execution plan and marking requirements

## Scope
Implement the approved fixed-evidence study, using subscriptions only (confirmed 5 November).
No paid APIs, no full Zypher agent, and no changes to the submitted proposal.

## What supports a strong grade
The handout requires a research question, meaningful comparisons, a controlled intervention,
multiple metrics, an ablation, qualitative error analysis and an evidence-based conclusion.
Our four conditions address these requirements. Code alone does not earn full marks:
the progress meeting/report (15), presentation/viva/demo (35), and final report (35)
remain course deliverables. Proposal/initial meeting account for the other 15 points.

## Stages and gates
1. Inspect and validate the real DDxPlus schema. Construct 50 validation and 200 test
   cases, preserving known findings and separating labels. Record source hashes and seed.
2. Verify subscription authentication, exact model identifiers and tool isolation.
   Reject a backend if it can access files/tools or silently falls back.
3. Run a small validation-only pilot: clinical reference, two patient paraphrases,
   plain rewrites and structured normalization, on two models where available.
4. Inspect semantic checks, malformed outputs and real model accuracy. Fix problems
   only on validation cases. Cache raw model responses and report all failures.
5. Freeze the protocol before final testing. Generate test variants and a meaning-audit
   sheet. The proposed manual audit is a real gate, not a claim that a model's approval
   proves equivalence. Obtain independent human review for at least 40 random variants
   plus flags; do not label LLM-only review as human validation.
6. Run the full matched evaluation only after access and semantic-quality gates pass.
   Score top-1/top-3, macro-F1, invalid outputs, consistency, runtime and usage.
   Bootstrap patients, not individual paraphrases. Investigate 20-50 errors.
7. Produce plots, analysis, progress report, final report and presentation from actual
   results. Keep synthetic-language and benchmark limitations explicit.

## Initial access observations (before final model selection)
DDxPlus files already exist locally. Both CLI clients report subscription login.
The first Codex tool-surface probe exposed orchestration tools despite disabling the
shell; a later attempt hit model capacity. Codex isolation is not established.
Claude safe mode supports an empty tools list; the first probe returned one turn
and zero tools. Its sonnet alias resolved to claude-sonnet-5-5; pin that identifier.
These are access probes, not study findings. No final-model choice is made yet.

## Completed evaluation (6 November)

The main 199-patient evaluation, post-processing audits, sensitivity analysis, plots and
error-pattern exports are complete. See reports/results-summary.md and HANDOFF.md.
Both final diagnostic models are Claude variants; no independent-provider replication
or human per-row truth is claimed. Remaining course steps are the report/meeting/viva
deliverables, not more inference needed to reproduce these results.
