# Validation pilot results

Attempted 10 validation patients; 9 passed the automated equivalence screen. No held-out cases were sent to models.

| Model | Condition | Patients | Responses | Top-1 | Top-3 | Invalid |
|---|---|---:|---:|---:|---:|---:|
| claude-sonnet-5-5 | clinical | 9 | 9 | 88.89% | 100.0% | 0 |
| claude-sonnet-5-5 | patient | 9 | 18 | 88.89% | 100.0% | 0 |
| claude-sonnet-5-5 | rewrite | 9 | 18 | 88.89% | 100.0% | 0 |
| claude-sonnet-5-5 | normalized | 9 | 18 | 88.89% | 100.0% | 0 |
| claude-opus-5-5 | clinical | 9 | 9 | 100.0% | 100.0% | 0 |
| claude-opus-5-5 | patient | 9 | 18 | 100.0% | 100.0% | 0 |
| claude-opus-5-5 | rewrite | 9 | 18 | 94.44% | 100.0% | 0 |
| claude-opus-5-5 | normalized | 9 | 18 | 94.44% | 100.0% | 0 |

## Paired changes

- claude-sonnet-5-5: patient minus clinical: {'patients': 9, 'change_pp': 0.0, 'ci95_pp': [0.0, 0.0]}
- claude-sonnet-5-5: rewrite minus patient: {'patients': 9, 'change_pp': 0.0, 'ci95_pp': [-16.67, 16.67]}
- claude-sonnet-5-5: normalized minus patient: {'patients': 9, 'change_pp': 0.0, 'ci95_pp': [0.0, 0.0]}
- claude-sonnet-5-5: normalized minus rewrite: {'patients': 9, 'change_pp': 0.0, 'ci95_pp': [-16.67, 16.67]}
- claude-opus-5-5: patient minus clinical: {'patients': 9, 'change_pp': 0.0, 'ci95_pp': [0.0, 0.0]}
- claude-opus-5-5: rewrite minus patient: {'patients': 9, 'change_pp': -5.56, 'ci95_pp': [-16.67, 0.0]}
- claude-opus-5-5: normalized minus patient: {'patients': 9, 'change_pp': -5.56, 'ci95_pp': [-16.67, 0.0]}
- claude-opus-5-5: normalized minus rewrite: {'patients': 9, 'change_pp': 0.0, 'ci95_pp': [0.0, 0.0]}

## Interpretation limits

- These are exploratory development results, not the final 200-patient study.
- The sample is very small and disease-stratified; it does not estimate natural clinical accuracy.
- Both diagnostic models are Claude variants, not independent-provider replication.
- Automated equivalence approval is imperfect; a human semantic audit is still pending.
- Failed meaning checks are reported, and excluded before diagnostic outcomes are known.
- No paid API credentials were used. CLI dollar estimates are list-price equivalents, not charges.
- Errors and review sheets accompany the raw calls; no conclusions about clinical readiness.

## Usage

```json
{
  "completed_calls": 182,
  "failed_calls": 0,
  "aggregate_call_seconds": 1098.5,
  "estimated_list_price_usd_NOT_charged_api_spend": 1.7784
}
```

## Initial error inspection

All 126 diagnostic responses were valid ranked lists, and every reference diagnosis
appeared in the top three. There were nine top-1 errors, concentrated in two patients.
The stable-angina reference was sometimes ranked below other cardiac labels. A plain
rewrite also changed one correct acute-laryngitis answer into another upper-airway label.
Those are observed ranking changes, not evidence that one phrasing is clinically wrong.

The independent automated screen rejected one of the ten source patients because a
paraphrase converted an either/or finding into a conjunction. The exclusion happened
before diagnostics. Nine accepted patients are too few for a general accuracy claim.
Degenerate [0,0] paired bootstrap intervals simply reflect identical observed paired
outcomes in this sample; they do not establish that the true wording effect is zero.

A qualitative review also found that some nominally everyday descriptions retained
jargon, including "epigastric" and "thoracic spine." The equivalence screen tested facts,
not whether the text was sufficiently lay. The next development pass must audit style
as well as equivalence; the current pilot is a pipeline check, not validation of realistic
patient language. The official metadata also contains awkward translations and raw
scales, which must be preserved or explicitly documented rather than silently repaired.

## What remains before the final study

1. Complete the 40-variant review sheet at `reports/meaning-audit/review.html` and record
   reviewer decisions in its adjacent CSV. The sheet currently has no human approvals.
2. Resolve jargon retention and document any source-decoding clarifications on validation
   data, then repeat a development check if the prompt changes.
3. Freeze final model/access/prompt/exclusion settings. Either establish independent-provider
   replication or explicitly retain and discuss the same-provider design.
4. Generate and audit held-out variants, then run the full 200-patient evaluation.
5. Complete error analysis, progress report, final report and viva preparation.
