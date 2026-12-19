# Constraints

## Never

- Put reference diagnoses or differential labels into generation, preprocessing, checking, or diagnostic prompts: they are scoring data only.
- Treat missing/unasked findings as absent: that changes the patient facts.
- Filter cases according to diagnostic success or tune prompts on held-out test answers: that biases results.
- Repair normalization outputs using original facts before scoring: extraction mistakes are part of the intervention's performance.
- Call generated descriptions real patient conversations or describe benchmark accuracy as clinical validation.
- Present earlier Zypher results as results of this study, or silently run its full agent/MLP/resolver.
- Commit credentials, subscription tokens, or account configuration into the shared project.

## Always

- Keep patient IDs, visible facts, diagnosis options, and diagnostic instructions matched across conditions.
- Freeze model/access configuration, prompt versions, sampling, and quality-control rules before final testing.
- Keep labels separate from model-visible inputs; audit leakage in serialization and CLI file/tool access.
- Keep paraphrases grouped by patient when estimating confidence intervals.
- Record failed calls, exclusions, invalid diagnoses, usage, run dates, and provider/CLI details.
- Distinguish completed checks from planned checks; disclose reused code according to course requirements.

## Agree with the group before proceeding

- Model access, actual spending/usage budget, major changes to scope, or any external submission.
