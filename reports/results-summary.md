# Results summary: clinical vs. patient language

The held-out evaluation is complete: 200 synthetic DDxPlus patients were attempted,
199 were retained after pre-diagnostic checks, and all 49 reference diseases remain
represented. One malformed generation was excluded. The matched evaluation contains
2,786 diagnostic responses from Sonnet 5.5 and Opus 5.5. All inference used subscription
CLI access with no tools, no MCP servers and fresh sessions.

## What the experiment found

| Input | Sonnet top-1 | Opus top-1 |
|---|---:|---:|
| Clinical wording | 78.39% | 85.43% |
| Patient wording | 76.38% | 81.16% |
| Plain rewrite | 76.13% | 81.16% |
| Structured notes | 76.38% | 82.41% |

Clinical wording has one response per model/patient. The other conditions have two
patient variants per model/patient. Patients, not those individual variants, are the
unit of the paired bootstrap.

Opus lost 4.27 percentage points with patient wording; its nominal paired 95% interval
is -7.79 to -1.01 points. Sonnet lost 2.01 points, with an interval of -5.53 to +1.26.
This is evidence of an Opus wording gap in this setting, not a universal claim about LLMs.
The intervals are nominal and are not adjusted for all reported comparisons.

Structured notes recovered 1.26 points for Opus relative to patient wording, but the
interval is -1.51 to +4.27. Sonnet's change is zero, with an interval of -3.02 to +3.02.
The structured-versus-plain-rewrite ablation also includes zero for both models. We
therefore do not have clear evidence that normalization reliably improves accuracy.
A negative or inconclusive intervention result is a finding, not a reason to change the
held-out scoring rules.

Opus retained the same valid first diagnosis across the two patient descriptions for
183/199 patients (91.96%); Sonnet did so for 175/199 (87.94%). Five Sonnet responses
were invalid under the frozen parser, and were counted as failures. Opus had no invalid
responses. All 2,786 responses remain in their expected denominators.

## Why the audit mattered

The supplied validation audit was LLM-assisted: 24 PASS, 10 FAIL and 6 UNCERTAIN rows.
We retained those verdicts and repaired generation rules on validation data before
freezing the protocol. The revised 20-patient validation cohort passed after one repair
round. No independent human per-row validation is claimed.

On the held-out cohort, 128 of 199 usable generations passed immediately. Seventy-one
entered repair: 55 had only factual flags, 14 had only style flags, and two had both.
Nine needed the second repair round. The same critic accepted all 199 after repairs.
These are model-judged acceptance rates, not proven clinical equivalence rates.

## Fidelity scores need careful interpretation

The post-inference critic audited all 796 preprocessing outputs without filtering any
diagnostic outcomes. It produced 397 structurally valid judgments out of 398 for each
preprocessing condition. Conservative finding-group F1 was 0.964 for plain rewrites
and 0.956 for structured notes. Groups include age/sex and recorded evidence IDs,
not individually expert-labelled clinical assertions.

A large part of the structured-note flags concerns interpretation of the travel code
N: 193 of its 285 changed-group flags involved E_204. That must not be equated with
193 confirmed medical errors. The official documentation says default values indicate
non-synthesized evidence; some English labels remain terse raw codes. Source coding
and our conservative literal-preservation criterion affect this score.

An explicitly post-hoc sensitivity analysis used 396 matched patient/variant pairs and
excluded categorical/multichoice groups with raw N/Y/NA, the source typo palace, or
documented default values. It retained added-fact flags and all other source fields.
F1 became 0.971 for rewrites and 0.984 for structured notes. This reversal shows why
we cannot use the raw fidelity ranking as proof that one method is clinically safer.
Neither analysis changes the primary diagnostic scores or case exclusions.

[Official evidence/default-value documentation](https://github.com/mila-iqia/ddxplus/blob/main/README.md#evidence-description)

## Concrete examples and error analysis

We exported class metrics for all 49 labels and sampled 30 patients with at least one
first-choice error. Their 234 error responses contain 160 ranking failures where the
reference remained in the top three, 72 top-three misses, and two formatting failures.
Those counts describe the selected review sample, not the population distribution of
all errors. Categories are observable output patterns, not inferred clinical mechanisms.

- In test:108161, variant 1, Opus placed the Pericarditis reference second for patient
  wording and first for structured notes. The critic flagged no changed/missing/added
  findings for that normalized output. This illustrates an individual improvement.
- In test:28567, variant 2, Opus placed the Influenza reference first for patient wording
  and second after normalization. The critic flagged a dropped belief qualifier and a
  narrowed alternative in E_129. The flag and rank change co-occur; this does not prove
  that the wording change alone caused the error.
- Some Sonnet outputs returned two JSON objects while correcting a label spelling.
  The fixed parser rejected them. They are pipeline formatting failures, and should
  not be described as unambiguous failures of medical knowledge.

## What is complete, and what remains

Complete: data cohorts/provenance, audit follow-up, frozen protocol, full matched
inference, accuracy/F1 and paired intervals, class tables, consistency, error-pattern
exports, post-processing fidelity audit, plots, and cached raw responses. Nine tests
passed and lint was clean. See main-results.md for full numbers and error-review.md
for the sampled patients.

The research design and implemented evaluation address the handout's baselines,
intervention, ablation, multiple metrics and error-analysis requirements. Full marks
cannot be guaranteed. The progress meeting/report, final written report, presentation,
and viva are still course deliverables. This summary is evidence for those deliverables,
not a claim that the course submission or viva has been completed.

Main limitations: one synthetic benchmark; two models from the same provider; model-
assisted semantic/style judgments; source ambiguities; one response per exact diagnostic
prompt; CLI-default reasoning settings; and possible provider pretraining familiarity
with public DDxPlus. Held-out means not used for our development, not proven unseen in
pretraining. The critic is also one evaluated model, which can bias audit judgments.
