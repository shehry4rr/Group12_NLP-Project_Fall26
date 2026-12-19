# Observable error review

30 randomly sampled patients with at least one top-1 failure. These are output-pattern categories, not inferred clinical reasoning mechanisms.

## test:33119

Reference: Atrial fibrillation.

- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Atrial fibrillation", "Acute pulmonary edema"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Atrial fibrillation", "Acute pulmonary edema"]}

## test:36738

Reference: URTI.

- claude-sonnet-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "Influenza", "URTI"]}
- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "Influenza", "URTI"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "URTI", "Influenza"]}
- claude-opus-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-opus-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "Acute rhinosinusitis", "URTI"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "Acute rhinosinusitis", "URTI"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "Acute rhinosinusitis", "URTI"]}
- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "Acute rhinosinusitis", "URTI"]}
- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "URTI", "Influenza"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "Influenza", "URTI"]}
- claude-opus-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "Acute rhinosinusitis", "URTI"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "Influenza", "URTI"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "Acute rhinosinusitis", "URTI"]}
- claude-opus-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "Influenza", "URTI"]}

## test:124202

Reference: URTI.

- claude-sonnet-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "Acute rhinosinusitis", "URTI"]}
- claude-opus-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "Acute rhinosinusitis", "URTI"]}
- claude-opus-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "Influenza", "URTI"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "Acute rhinosinusitis", "URTI"]}
- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "Influenza", "URTI"]}
- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "Influenza", "URTI"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-opus-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "Acute rhinosinusitis", "URTI"]}
- claude-opus-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}

## test:32015

Reference: Sarcoidosis.

- claude-opus-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Sarcoidosis"]}
- claude-opus-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["HIV (initial infection)", "SLE", "Sarcoidosis"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "Sarcoidosis", "HIV (initial infection)"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Sarcoidosis"]}
- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "Sarcoidosis", "HIV (initial infection)"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "Sarcoidosis", "HIV (initial infection)"]}
- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["HIV (initial infection)", "SLE", "Sarcoidosis"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "Sarcoidosis", "HIV (initial infection)"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Sarcoidosis"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "Sarcoidosis", "HIV (initial infection)"]}
- claude-opus-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "Sarcoidosis", "HIV (initial infection)"]}

## test:129005

Reference: Acute laryngitis.

- claude-sonnet-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Viral pharyngitis", "Acute laryngitis", "URTI"]}
- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Viral pharyngitis", "Acute laryngitis", "URTI"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Viral pharyngitis", "Acute laryngitis", "URTI"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Viral pharyngitis", "Acute laryngitis", "URTI"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Viral pharyngitis", "URTI", "Acute laryngitis"]}
- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Viral pharyngitis", "URTI", "Acute laryngitis"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Viral pharyngitis", "URTI", "Acute laryngitis"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Viral pharyngitis", "Acute laryngitis", "URTI"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Viral pharyngitis", "URTI", "Acute laryngitis"]}

## test:28567

Reference: Influenza.

- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["URTI", "Acute rhinosinusitis", "Influenza"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["URTI", "Influenza", "Acute rhinosinusitis"]}
- claude-opus-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["HIV (initial infection)", "Influenza", "URTI"]}

## test:83488

Reference: Pneumonia.

- claude-opus-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Tuberculosis", "Pneumonia", "Acute COPD exacerbation / infection"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Tuberculosis", "Pneumonia", "Pulmonary neoplasm"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Tuberculosis", "Pneumonia", "Pulmonary neoplasm"]}
- claude-opus-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Tuberculosis", "Pneumonia", "Acute COPD exacerbation / infection"]}

## test:228

Reference: Chagas.

- claude-sonnet-5-5, clinical variant 0: reference missing from top three. {"diagnoses": ["Influenza", "Pneumonia", "HIV (initial infection)"]}
- claude-sonnet-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["Influenza", "Pneumonia", "HIV (initial infection)"]}
- claude-sonnet-5-5, patient variant 2: reference missing from top three. {"diagnoses": ["Influenza", "Pneumonia", "HIV (initial infection)"]}
- claude-opus-5-5, patient variant 2: reference missing from top three. {"diagnoses": ["HIV (initial infection)", "Influenza", "Pneumonia"]}
- claude-opus-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["HIV (initial infection)", "Influenza", "Pneumonia"]}
- claude-sonnet-5-5, rewrite variant 1: reference missing from top three. {"diagnoses": ["Influenza", "HIV (initial infection)", "Pneumonia"]}
- claude-sonnet-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Influenza", "HIV (initial infection)", "URTI"]}
- claude-opus-5-5, rewrite variant 1: reference missing from top three. {"diagnoses": ["HIV (initial infection)", "Sarcoidosis", "Tuberculosis"]}
- claude-sonnet-5-5, rewrite variant 2: reference missing from top three. {"diagnoses": ["HIV (initial infection)", "Influenza", "SLE"]}
- claude-opus-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "HIV (initial infection)", "Chagas"]}
- claude-opus-5-5, rewrite variant 2: reference missing from top three. {"diagnoses": ["HIV (initial infection)", "Influenza", "Pneumonia"]}
- claude-sonnet-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["Influenza", "HIV (initial infection)", "Pneumonia"]}
- claude-opus-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["HIV (initial infection)", "Influenza", "Pneumonia"]}

## test:88053

Reference: Bronchitis.

- claude-sonnet-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-opus-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-opus-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-opus-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-opus-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}

## test:111

Reference: Sarcoidosis.

- claude-sonnet-5-5, clinical variant 0: reference missing from top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Guillain-Barr\u00e9 syndrome"]}
- claude-sonnet-5-5, patient variant 2: reference missing from top three. {"diagnoses": ["Panic attack", "SLE", "Guillain-Barr\u00e9 syndrome"]}
- claude-sonnet-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["SLE", "Possible NSTEMI / STEMI", "Panic attack"]}
- claude-opus-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Sarcoidosis"]}
- claude-opus-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Sarcoidosis"]}
- claude-opus-5-5, patient variant 2: reference missing from top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Guillain-Barr\u00e9 syndrome"]}
- claude-sonnet-5-5, rewrite variant 1: reference missing from top three. {"diagnoses": ["SLE", "Pulmonary embolism", "Possible NSTEMI / STEMI"]}
- claude-sonnet-5-5, rewrite variant 2: reference missing from top three. {"diagnoses": ["SLE", "Pulmonary embolism", "HIV (initial infection)"]}
- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Sarcoidosis"]}
- claude-sonnet-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Panic attack"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Sarcoidosis"]}
- claude-opus-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Anemia", "SLE", "Pulmonary embolism"]}
- claude-sonnet-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Panic attack"]}
- claude-opus-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Anemia"]}

## test:129596

Reference: Viral pharyngitis.

- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["URTI", "Viral pharyngitis", "Acute rhinosinusitis"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["URTI", "Viral pharyngitis", "Acute rhinosinusitis"]}

## test:181

Reference: Pneumonia.

- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Influenza"]}

## test:82643

Reference: Tuberculosis.

- claude-sonnet-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Pulmonary embolism"]}
- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Pulmonary embolism"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Pulmonary embolism"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Pulmonary embolism"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Pulmonary embolism"]}
- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Pulmonary embolism", "Tuberculosis"]}
- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Bronchiectasis"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Pulmonary embolism"]}
- claude-opus-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Pulmonary embolism"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Pulmonary embolism", "Tuberculosis"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Pulmonary embolism"]}

## test:58133

Reference: Bronchiectasis.

- claude-sonnet-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchospasm / acute asthma exacerbation"]}
- claude-opus-5-5, clinical variant 0: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchospasm / acute asthma exacerbation"]}
- claude-sonnet-5-5, clinical variant 0: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchospasm / acute asthma exacerbation"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchiectasis"]}
- claude-opus-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchospasm / acute asthma exacerbation"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchiectasis"]}
- claude-opus-5-5, rewrite variant 1: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Bronchospasm / acute asthma exacerbation", "Pneumonia"]}
- claude-sonnet-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchospasm / acute asthma exacerbation"]}
- claude-sonnet-5-5, rewrite variant 2: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}
- claude-opus-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchospasm / acute asthma exacerbation"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchiectasis"]}
- claude-sonnet-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchospasm / acute asthma exacerbation"]}
- claude-opus-5-5, rewrite variant 2: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchospasm / acute asthma exacerbation"]}
- claude-opus-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchitis"]}

## test:130812

Reference: Stable angina.

- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Stable angina"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Unstable angina", "Stable angina", "Possible NSTEMI / STEMI"]}
- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Stable angina"]}
- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Unstable angina", "Stable angina", "Possible NSTEMI / STEMI"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Unstable angina", "Possible NSTEMI / STEMI", "Stable angina"]}
- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Unstable angina", "Possible NSTEMI / STEMI", "Stable angina"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Unstable angina", "Stable angina", "Possible NSTEMI / STEMI"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Stable angina"]}

## test:31070

Reference: Acute rhinosinusitis.

- claude-opus-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Chronic rhinosinusitis", "Acute rhinosinusitis", "Allergic sinusitis"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Allergic sinusitis", "Acute rhinosinusitis", "Chronic rhinosinusitis"]}
- claude-opus-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Chronic rhinosinusitis", "Acute rhinosinusitis", "Allergic sinusitis"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Chronic rhinosinusitis", "Acute rhinosinusitis", "Allergic sinusitis"]}
- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Chronic rhinosinusitis", "Allergic sinusitis", "Acute rhinosinusitis"]}
- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Chronic rhinosinusitis", "Acute rhinosinusitis", "Allergic sinusitis"]}
- claude-opus-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Chronic rhinosinusitis", "Acute rhinosinusitis", "Allergic sinusitis"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Allergic sinusitis", "Acute rhinosinusitis", "Chronic rhinosinusitis"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Chronic rhinosinusitis", "Acute rhinosinusitis", "Allergic sinusitis"]}
- claude-opus-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Chronic rhinosinusitis", "Acute rhinosinusitis", "Allergic sinusitis"]}

## test:123819

Reference: Larygospasm.

- claude-sonnet-5-5, clinical variant 0: reference missing from top three. {"diagnoses": ["Bronchospasm / acute asthma exacerbation", "Acute laryngitis", "Croup"]}
- claude-sonnet-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["Acute laryngitis", "URTI", "Bronchospasm / acute asthma exacerbation"]}
- claude-sonnet-5-5, patient variant 2: reference missing from top three. {"diagnoses": ["Acute laryngitis", "Bronchospasm / acute asthma exacerbation", "URTI"]}
- claude-opus-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Bronchospasm / acute asthma exacerbation", "Larygospasm", "Croup"]}
- claude-sonnet-5-5, rewrite variant 2: reference missing from top three. {"diagnoses": ["Bronchospasm / acute asthma exacerbation", "Acute laryngitis", "Croup"]}
- claude-sonnet-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Bronchospasm / acute asthma exacerbation", "Acute laryngitis", "URTI"]}
- claude-sonnet-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["Acute laryngitis", "URTI", "Bronchospasm / acute asthma exacerbation"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute laryngitis", "Larygospasm", "Bronchospasm / acute asthma exacerbation"]}

## test:129315

Reference: Myocarditis.

- claude-sonnet-5-5, clinical variant 0: reference missing from top three. {"diagnoses": ["Pericarditis", "Pneumonia", "Spontaneous pneumothorax"]}
- claude-opus-5-5, clinical variant 0: reference missing from top three. {"diagnoses": ["Pericarditis", "Acute pulmonary edema", "Spontaneous pneumothorax"]}
- claude-sonnet-5-5, patient variant 2: reference missing from top three. {"diagnoses": ["Acute pulmonary edema", "Pericarditis", "Pneumonia"]}
- claude-sonnet-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["Pericarditis", "Pulmonary embolism", "Acute pulmonary edema"]}
- claude-opus-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["Pericarditis", "Acute pulmonary edema", "Spontaneous pneumothorax"]}
- claude-opus-5-5, patient variant 2: reference missing from top three. {"diagnoses": ["Acute pulmonary edema", "Pericarditis", "Pulmonary embolism"]}
- claude-sonnet-5-5, rewrite variant 1: reference missing from top three. {"diagnoses": ["Pericarditis", "Pneumonia", "Acute pulmonary edema"]}
- claude-sonnet-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Acute pulmonary edema", "Pericarditis", "Pneumonia"]}
- claude-opus-5-5, rewrite variant 1: reference missing from top three. {"diagnoses": ["Acute pulmonary edema", "Pericarditis", "Spontaneous pneumothorax"]}
- claude-opus-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Pericarditis", "Acute pulmonary edema", "Spontaneous pneumothorax"]}
- claude-opus-5-5, rewrite variant 2: reference missing from top three. {"diagnoses": ["Pericarditis", "Spontaneous pneumothorax", "Pulmonary embolism"]}
- claude-sonnet-5-5, rewrite variant 2: reference missing from top three. {"diagnoses": ["Pericarditis", "Pneumonia", "Pulmonary embolism"]}
- claude-opus-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["Pericarditis", "Acute pulmonary edema", "Spontaneous pneumothorax"]}
- claude-sonnet-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["Pericarditis", "Acute pulmonary edema", "Pneumonia"]}

## test:32760

Reference: Stable angina.

- claude-sonnet-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Stable angina"]}
- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Stable angina"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Stable angina"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Stable angina"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Stable angina"]}
- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Stable angina"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Possible NSTEMI / STEMI", "Unstable angina", "Stable angina"]}

## test:92347

Reference: Larygospasm.

- claude-sonnet-5-5, clinical variant 0: reference missing from top three. {"diagnoses": ["Bronchospasm / acute asthma exacerbation", "Acute laryngitis", "URTI"]}
- claude-sonnet-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["Acute laryngitis", "Bronchospasm / acute asthma exacerbation", "URTI"]}
- claude-opus-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["Bronchospasm / acute asthma exacerbation", "Acute COPD exacerbation / infection", "Bronchitis"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute laryngitis", "Bronchospasm / acute asthma exacerbation", "Larygospasm"]}
- claude-opus-5-5, patient variant 2: reference missing from top three. {"diagnoses": ["Bronchospasm / acute asthma exacerbation", "Acute laryngitis", "Croup"]}
- claude-sonnet-5-5, rewrite variant 1: reference missing from top three. {"diagnoses": ["Bronchospasm / acute asthma exacerbation", "Acute laryngitis", "Acute COPD exacerbation / infection"]}
- claude-sonnet-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Acute laryngitis", "Bronchospasm / acute asthma exacerbation", "URTI"]}
- claude-sonnet-5-5, rewrite variant 2: format failure. {}
- claude-sonnet-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["Acute laryngitis", "Bronchospasm / acute asthma exacerbation", "URTI"]}

## test:60902

Reference: Viral pharyngitis.

- claude-sonnet-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Acute laryngitis", "Viral pharyngitis", "URTI"]}
- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Viral pharyngitis", "Tuberculosis"]}
- claude-opus-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Tuberculosis", "Viral pharyngitis", "Pneumonia"]}
- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Viral pharyngitis", "Tuberculosis"]}
- claude-sonnet-5-5, rewrite variant 1: reference missing from top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Acute laryngitis"]}
- claude-sonnet-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Pneumonia", "Tuberculosis", "Acute laryngitis"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Pneumonia", "Viral pharyngitis", "Acute laryngitis"]}
- claude-sonnet-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["Tuberculosis", "Pneumonia", "Acute laryngitis"]}
- claude-opus-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Tuberculosis", "Viral pharyngitis", "URTI"]}

## test:21221

Reference: Sarcoidosis.

- claude-sonnet-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["HIV (initial infection)", "SLE", "Sarcoidosis"]}
- claude-opus-5-5, clinical variant 0: reference missing from top three. {"diagnoses": ["Chagas", "Guillain-Barr\u00e9 syndrome", "HIV (initial infection)"]}
- claude-sonnet-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Guillain-Barr\u00e9 syndrome"]}
- claude-opus-5-5, patient variant 1: reference missing from top three. {"diagnoses": ["Chagas", "HIV (initial infection)", "SLE"]}
- claude-sonnet-5-5, patient variant 2: reference missing from top three. {"diagnoses": ["Chagas", "HIV (initial infection)", "SLE"]}
- claude-opus-5-5, patient variant 2: reference missing from top three. {"diagnoses": ["Chagas", "SLE", "HIV (initial infection)"]}
- claude-opus-5-5, rewrite variant 1: reference missing from top three. {"diagnoses": ["Chagas", "HIV (initial infection)", "SLE"]}
- claude-opus-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["Chagas", "SLE", "HIV (initial infection)"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["HIV (initial infection)", "SLE", "Sarcoidosis"]}
- claude-sonnet-5-5, normalized variant 1: reference missing from top three. {"diagnoses": ["HIV (initial infection)", "SLE", "Guillain-Barr\u00e9 syndrome"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Sarcoidosis"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "HIV (initial infection)", "Sarcoidosis"]}
- claude-opus-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["SLE", "Sarcoidosis", "HIV (initial infection)"]}
- claude-sonnet-5-5, normalized variant 2: reference missing from top three. {"diagnoses": ["HIV (initial infection)", "SLE", "Guillain-Barr\u00e9 syndrome"]}

## test:27554

Reference: Localized edema.

- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute pulmonary edema", "Localized edema", "Anemia"]}
- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute pulmonary edema", "Localized edema", "Pulmonary embolism"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute pulmonary edema", "Localized edema", "Anemia"]}

## test:113542

Reference: Atrial fibrillation.

- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["PSVT", "Atrial fibrillation", "Anemia"]}

## test:100369

Reference: Bronchiectasis.

- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Pneumonia", "Bronchiectasis"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Bronchiectasis", "Pneumonia"]}
- claude-sonnet-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Bronchiectasis", "Pneumonia"]}

## test:62196

Reference: Pancreatic neoplasm.

- claude-sonnet-5-5, patient variant 2: format failure. {}

## test:82712

Reference: Atrial fibrillation.

- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute pulmonary edema", "Atrial fibrillation", "Acute COPD exacerbation / infection"]}

## test:63399

Reference: URTI.

- claude-sonnet-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "URTI", "Influenza"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "Influenza", "URTI"]}
- claude-opus-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "URTI", "Influenza"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute rhinosinusitis", "URTI", "Influenza"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}

## test:83752

Reference: Bronchiectasis.

- claude-sonnet-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Bronchiectasis", "Pneumonia"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Acute COPD exacerbation / infection", "Bronchiectasis", "Pneumonia"]}

## test:14370

Reference: URTI.

- claude-sonnet-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-sonnet-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-opus-5-5, clinical variant 0: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-opus-5-5, patient variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-opus-5-5, patient variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-sonnet-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-opus-5-5, rewrite variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-opus-5-5, rewrite variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-opus-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-opus-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-sonnet-5-5, normalized variant 2: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}
- claude-sonnet-5-5, normalized variant 1: ranking failure: reference retained in top three. {"diagnoses": ["Influenza", "URTI", "Acute rhinosinusitis"]}

## Category counts within this review sample

{
  "ranking failure: reference retained in top three": 160,
  "reference missing from top three": 72,
  "format failure": 2
}

Raw source facts and complete descriptions remain in data/private and runs/main/prepared.json. Any claim about factual omissions must be supported by the separate fidelity audit, not guessed from a wrong label.
