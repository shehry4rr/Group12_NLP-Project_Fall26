# Roman Urdu extension results

Post-hoc extension, run 20 Dec 2026 after the English results were known. One Roman Urdu patient
description per test patient (199), written by Sonnet 5.5 from the same fact record under the same
faithfulness rules, screened by Opus 5.5 (equivalence + Roman Urdu style), one repair round from
the checker's findings. Every patient diagnosed whatever the screen said. Same English instruction
and 49 labels. Code: `experiment/roman_urdu.py`. Run: `runs/roman-urdu/`.

- Texts: 199 of 199 generated; 118 failed the first screen and were rewritten once; 165 passed after.
- 6 generation calls returned malformed JSON on the first pass and were retried on resume
  (`runs/roman-urdu-console-resume.log`; first-pass numbers kept in `runs/roman-urdu-first-pass-analysis.json`).
- Median length: Roman Urdu 240 words, English patient 186, clinical 145.

| Model | Top-1 | Top-3 | Invalid | Macro-F1 | RU − clinical (95% CI) | RU − patient (95% CI) |
|---|---:|---:|---:|---:|---|---|
| Sonnet 5.5 | 70.35 | 90.45 | 2 | 0.6699 | −8.04 [−13.07, −3.02] | −6.03 [−10.30, −1.76] |
| Opus 5.5 | 81.91 | 95.48 | 0 | 0.7960 | −3.52 [−7.04, 0.00] | +0.75 [−2.26, +3.77] |
| GPT-6 Luna | 69.85 | 86.93 | 1 | 0.6683 | −4.52 [−9.05, 0.00] | −3.52 [−8.29, +1.01] |
| GPT-6.1 Sol | 79.90 | 93.97 | 0 | 0.7634 | −2.01 [−4.02, −0.50] | −1.76 [−3.77, 0.00] |

Paired bootstrap over patients, 2,000 resamples, seed 73 (patient = mean of the two English
paraphrases). Screened-only check (165 patients): Sonnet −9.09 [−15.15, −3.64] and Sol −2.42
[−4.85, −0.61] vs clinical; Opus and Luna intervals include zero.
