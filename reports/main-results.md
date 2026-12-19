# Held-out evaluation results

Attempted 200 test patients; 199 passed the pre-diagnostic equivalence/style screen. Evaluated 2786 matched diagnostic responses.

| Model | Condition | Patients | Responses | Top-1 | Top-3 | Invalid |
|---|---|---:|---:|---:|---:|---:|
| claude-sonnet-5-5 | clinical | 199 | 199 | 78.39% | 92.96% | 1 |
| claude-sonnet-5-5 | patient | 199 | 398 | 76.38% | 92.96% | 1 |
| claude-sonnet-5-5 | rewrite | 199 | 398 | 76.13% | 92.46% | 2 |
| claude-sonnet-5-5 | normalized | 199 | 398 | 76.38% | 91.71% | 1 |
| claude-opus-5-5 | clinical | 199 | 199 | 85.43% | 95.98% | 0 |
| claude-opus-5-5 | patient | 199 | 398 | 81.16% | 94.47% | 0 |
| claude-opus-5-5 | rewrite | 199 | 398 | 81.16% | 95.48% | 0 |
| claude-opus-5-5 | normalized | 199 | 398 | 82.41% | 95.48% | 0 |

## Paired changes

- claude-sonnet-5-5: patient minus clinical: {'patients': 199, 'change_pp': -2.01, 'ci95_pp': [-5.53, 1.26]}
- claude-sonnet-5-5: rewrite minus patient: {'patients': 199, 'change_pp': -0.25, 'ci95_pp': [-2.76, 2.26]}
- claude-sonnet-5-5: normalized minus patient: {'patients': 199, 'change_pp': 0.0, 'ci95_pp': [-3.02, 3.02]}
- claude-sonnet-5-5: normalized minus rewrite: {'patients': 199, 'change_pp': 0.25, 'ci95_pp': [-3.02, 3.52]}
- claude-opus-5-5: patient minus clinical: {'patients': 199, 'change_pp': -4.27, 'ci95_pp': [-7.79, -1.01]}
- claude-opus-5-5: rewrite minus patient: {'patients': 199, 'change_pp': 0.0, 'ci95_pp': [-2.76, 3.02]}
- claude-opus-5-5: normalized minus patient: {'patients': 199, 'change_pp': 1.26, 'ci95_pp': [-1.51, 4.27]}
- claude-opus-5-5: normalized minus rewrite: {'patients': 199, 'change_pp': 1.26, 'ci95_pp': [-0.75, 3.52]}

## Macro-F1 (all 49 labels)

- claude-sonnet-5-5 / clinical: 0.7458
- claude-sonnet-5-5 / patient: 0.7236
- claude-sonnet-5-5 / rewrite: 0.7201
- claude-sonnet-5-5 / normalized: 0.7199
- claude-opus-5-5 / clinical: 0.8278
- claude-opus-5-5 / patient: 0.7804
- claude-opus-5-5 / rewrite: 0.7822
- claude-opus-5-5 / normalized: 0.797

## Patient-paraphrase consistency

```json
{
  "claude-sonnet-5-5": {
    "patients": 199,
    "same_valid_top1": 175
  },
  "claude-opus-5-5": {
    "patients": 199,
    "same_valid_top1": 183
  }
}
```

## Interpretation limits

- Disease-stratified synthetic benchmark evaluation does not estimate natural clinical accuracy.
- Both models are Claude variants, not independent-provider replication.
- The supplied audit is LLM-assisted, with user authorization to proceed; no independent human per-row verdicts are claimed.
- Failed factual/style checks are excluded before diagnostic outcomes are known; report exclusions and class coverage.
- Preprocessing and diagnosis failures count as failures, not silently removed responses.
- Raw ambiguous metadata and synthetic patient-style text limit realism.
- Bootstrap intervals resample patients; degenerate intervals do not prove a true effect of exactly zero.
- No paid API credentials were used; CLI dollar estimates are list-price equivalents, not charges.

## Usage

```json
{
  "completed_calls": 4141,
  "failed_calls": 6,
  "aggregate_call_seconds": 25766.4,
  "estimated_list_price_usd_NOT_charged_api_spend": 49.5027
}
```
