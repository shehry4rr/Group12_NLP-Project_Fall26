# Clinical vs. Patient Language in LLM Diagnosis

CS 5316 NLP Theory and Applications, Fall 2026.
Schiza Zaheer, Muhammad Shehryar Asif, Hassan Ahmed, Abdul Moeed.

We test whether diagnostic LLMs give different answers when the same patient facts are written
in clinical language or in everyday patient language, and whether turning patient text into
structured notes first recovers any lost accuracy. We also test the same patients written in
Roman Urdu (Urdu typed in Latin letters).

## Results (top-1 accuracy, 199 DDxPlus test patients)

| Model | Clinical | Patient | Plain rewrite | Structured notes | Roman Urdu |
|---|---:|---:|---:|---:|---:|
| Sonnet 5.5 | 78.39 | 76.38 | 76.13 | 76.38 | 70.35 |
| Opus 5.5 | 85.43 | 81.16 | 81.16 | 82.41 | 81.91 |
| GPT-6 Luna | 74.37 | 73.37 | 74.12 | 73.62 | 69.85 |
| GPT-6.1 Sol | 81.91 | 81.66 | 82.41 | 81.91 | 79.90 |

Only Opus's patient-wording drop (−4.27 points, 95% paired interval [−7.79, −1.01]) excludes zero.
Structured notes changed top-1 by 0 to +1.3 points, and every interval includes zero.
Roman Urdu scored lower than clinical English for every model; the drop is clear for Sonnet (−8.04, [−13.07, −3.02])
and Sol (−2.01, [−4.02, −0.50]). Full tables: `reports/main-results.md`, `reports/four-model-results.md`,
`reports/roman-urdu-results.md`.

## Pipeline

1. `experiment/data.py` loads English DDxPlus, maps evidence codes to text, and draws a
   disease-stratified sample with a recorded seed.
2. `experiment/pilot.py` writes one clinical and two patient descriptions per case, checks meaning,
   makes the plain rewrite and the structured notes (from patient text only), and asks each model for
   three ranked diagnoses from the 49 labels.
3. `experiment/freeze.py` locks prompts and settings after validation (`reports/frozen-protocol.json`).
4. `experiment/analyze.py` scores top-1, top-3, macro-F1 and invalid outputs, and computes paired
   bootstrap intervals over patients (2,000 resamples, seed 73).
5. `experiment/openai_extension.py` runs the two GPT models on the same texts.
6. `experiment/fidelity.py` audits preprocessing against the source facts.
7. `experiment/roman_urdu.py` writes, screens and diagnoses one Roman Urdu description per patient
   (added after the English results), and scores it against the saved clinical and patient runs.

Prompts are in `experiment/prompts.py`. Design notes: `ARCHITECTURE.md`, `DECISIONS.md`, `CONSTRAINTS.md`.

## Run it

Python 3.9 or newer.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.lock
.venv/bin/pytest -q
```

Look at one patient's seven texts and every model's top three, from saved results (no model calls):

```bash
python3 demo/show_case.py test:108161
```

Re-running the models needs subscription-authenticated Claude and Codex CLIs and the English DDxPlus
release (https://github.com/mila-iqia/ddxplus). Pass its folder with `--dataset`:

```bash
.venv/bin/python -m experiment.data --dataset /path/to/english-ddxplus
.venv/bin/python -m experiment.pilot --split test --count 200 \
  --freeze reports/frozen-protocol.json --out runs/main --workers 3
.venv/bin/python -m experiment.analyze runs/main
.venv/bin/python -m experiment.roman_urdu --out runs/roman-urdu --workers 6
```

## Saved data

`runs/` holds every model response and checkpoint; `data/private/` holds the sampled cohorts and labels.
Both are git-ignored and ship only in the course Drive folder.

## Limits

Synthetic patients; the meaning audit relied on LLM judgments (24 pass, 10 fail, 6 uncertain of 40); the GPT
models and the Roman Urdu condition were added after the first results; Roman Urdu texts are model-written; models ran through subscription CLIs, not raw APIs.

## References

- Ceballos-Arroyo et al. Open (Clinical) LLMs are Sensitive to Instruction Phrasings. BioNLP 2024.
- Tchango et al. DDXPlus: A New Dataset for Automatic Medical Diagnosis. NeurIPS 2022.
- Ahmed, Awan, Taj. Zypher: A Cost-Efficient Diagnostic Agent for Sequential Medical Workup. 2026.
