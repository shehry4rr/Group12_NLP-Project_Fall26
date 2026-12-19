# Four-model comparison

The OpenAI extension reuses the original 199 accepted synthetic patients and 1393 texts. Each model has 199 clinical and 398 responses in each other condition. Invalid answers remain in the denominators.

## What the added models show

Structured notes changed top-1 accuracy by +0.25 percentage points relative to patient wording for both new models. Their nominal paired 95% intervals include zero: Luna [-2.76, 3.27] and Sol [-0.75, 1.26]. Plain rewrites improved each model by 0.75 points, also with intervals including zero. We did not detect a clear preprocessing benefit in either added model.

The patient-wording drop was 1.01 points for Luna and 0.25 points for Sol; both intervals include zero. Luna scored lower overall, but did not show a larger descriptive wording gap than the original models. This does not prove that the conditions are equivalent or that smaller models are universally robust. Opus's original wording gap remains model-specific evidence.

Sol returned the same valid top-1 diagnosis across both patient descriptions for 194/199 patients (97.49%); Luna did so for 177/199 (88.94%). All responses parsed as JSON. Four Luna lists violated the exact-label or distinct-choice rules and were retained as failures; no Sol list was invalid.

## Top-1 accuracy

| Model | Clinical | Patient wording | Plain rewrite | Structured notes |
|---|---:|---:|---:|---:|
| claude-sonnet-5-5 | 78.39% | 76.38% | 76.13% | 76.38% |
| claude-opus-5-5 | 85.43% | 81.16% | 81.16% | 82.41% |
| gpt-6-luna | 74.37% | 73.37% | 74.12% | 73.62% |
| gpt-6.1-sol | 81.91% | 81.66% | 82.41% | 81.91% |

## Added-model paired changes

- gpt-6-luna: patient minus clinical: -1.01 percentage points; nominal 95% patient-bootstrap interval [-5.03, 2.76].
- gpt-6-luna: rewrite minus patient: +0.75 percentage points; nominal 95% patient-bootstrap interval [-1.76, 3.02].
- gpt-6-luna: normalized minus patient: +0.25 percentage points; nominal 95% patient-bootstrap interval [-2.76, 3.27].
- gpt-6-luna: normalized minus rewrite: -0.50 percentage points; nominal 95% patient-bootstrap interval [-3.52, 2.51].
- gpt-6.1-sol: patient minus clinical: -0.25 percentage points; nominal 95% patient-bootstrap interval [-1.51, 1.26].
- gpt-6.1-sol: rewrite minus patient: +0.75 percentage points; nominal 95% patient-bootstrap interval [-1.01, 2.26].
- gpt-6.1-sol: normalized minus patient: +0.25 percentage points; nominal 95% patient-bootstrap interval [-0.75, 1.26].
- gpt-6.1-sol: normalized minus rewrite: -0.50 percentage points; nominal 95% patient-bootstrap interval [-2.01, 1.01].

## Detailed added-model metrics

| Model | Condition | Top-3 | Macro-F1 | Invalid |
|---|---|---:|---:|---:|
| gpt-6-luna | clinical | 87.44% | 0.7061 | 0 |
| gpt-6-luna | patient | 88.94% | 0.6948 | 1 |
| gpt-6-luna | rewrite | 89.2% | 0.7006 | 2 |
| gpt-6-luna | normalized | 89.95% | 0.7016 | 1 |
| gpt-6.1-sol | clinical | 91.96% | 0.7821 | 0 |
| gpt-6.1-sol | patient | 93.47% | 0.7773 | 0 |
| gpt-6.1-sol | rewrite | 93.97% | 0.7921 | 0 |
| gpt-6.1-sol | normalized | 94.72% | 0.7848 | 0 |

## Scope and limitations

- Added models were chosen after the original Claude results were seen; this is an extension, not an untouched original preregistration.
- All four conditions, candidate labels, texts and scoring rules remain fixed. There was no outcome-driven prompt tuning or case selection.
- OpenAI calls used ChatGPT subscription access through standalone Codex 0.166.0, with medium reasoning. Requested model identifiers are recorded; actual backend routing is not independently exposed by its JSONL.
- Claude used its recorded CLI defaults; reasoning budgets were not matched across providers. Absolute rankings do not isolate parameter count or model size.
- Leaf tools were disabled; the remaining wrapper failed closed in both model probes. CLI scaffolding differs across providers, so cross-provider differences include access/harness differences.
- A transport-parser amendment recovered 12 first completed answers from saved logs without new inference; original records and hashes are retained. Parallel-call counts changed operationally, with transitions logged. Total connection-fallback calls are listed below.
- The same Claude-generated preprocessing was reused for all models; preprocessing fidelity findings still apply.
- This synthetic, disease-stratified, fixed-evidence evaluation is not clinical validation. Semantic audits are LLM-assisted.
- Paired intervals resample patients 2000 times with seed 73; no multiple-comparison adjustment is applied.
- No paid API keys were used. Subscription usage is not a measure of paid API spending.

## Run evidence

```json
{
  "usage": {
    "unique_calls": 2786,
    "malformed_json": 0,
    "connection_fallback_calls": 422,
    "input_tokens": 22456312,
    "output_tokens": 137976,
    "aggregate_call_seconds": 18330.6,
    "wall_span_seconds": 2457.5
  },
  "consistency": {
    "gpt-6-luna": {
      "patients": 199,
      "same_valid_top1": 177
    },
    "gpt-6.1-sol": {
      "patients": 199,
      "same_valid_top1": 194
    }
  },
  "error_patterns": {
    "gpt-6-luna": {
      "invalid_ranked_list": 4,
      "reference_in_top3": 213,
      "reference_outside_top3": 148
    },
    "gpt-6.1-sol": {
      "invalid_ranked_list": 0,
      "reference_in_top3": 164,
      "reference_outside_top3": 87
    }
  }
}
```
