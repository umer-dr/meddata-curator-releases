# Synthetic Outpatient EHR Encounter Records (v1.0.1)

**100% synthetic. Zero real patient data. Zero PHI.**

Structured outpatient electronic health record (EHR) encounters for medical AI, health informatics, and tabular machine-learning practice. Each record is one synthetic outpatient visit with demographics, social history, vital signs, a coded problem list (ICD-10-CM), medications with dose/route/frequency/indication, allergies, lab results with flags, a short assessment summary, and a **follow-up priority label** (`routine`, `soon`, `urgent`).

Created by **Muhammad Umer Ariyan — Astronaut Solutions** · [muhammadumer.com](https://muhammadumer.com)

- Full paid pack (400 encounters from 320 synthetic patients): [product details](https://muhammadumer.com/products/)
- Free sample (40 encounters, stratified: 4 from each of 10 clinics): included under [`sample/`](sample/) (JSONL and CSV)

> GitHub note: this repository folder hosts the free sample as JSONL and CSV. The Parquet sample (`sample/outpatient_ehr_encounters_sample.parquet`) is available on [Kaggle](https://www.kaggle.com/datasets/muhammadumerariyan/synthetic-outpatient-ehr-encounters) and inside the free-sample ZIP (`outpatient-ehr-encounters-v1.0-free-sample.zip`).

---

## Why this dataset

Real EHR extracts are hard to share because of privacy rules. This pack gives you realistic, relational, EHR-style structure without any privacy risk, so you can:

- Practice loading and flattening nested EHR data (JSONL / Parquet → tabular features).
- Build and benchmark tabular classifiers for follow-up prioritization.
- Prototype problem-list, medication, allergy and lab analytics, including medication–allergy safety checks.
- Teach health informatics, ICD-10-CM coding concepts, and clinical feature engineering.
- Generate test fixtures for EHR dashboards and FHIR-mapping prototypes.

## Dataset statistics (v1.0.1)

| Statistic | Full pack | Free sample |
| :--- | ---: | ---: |
| Synthetic encounters | 400 | 40 |
| Synthetic patients | 320 (80 with 2 encounters) | 40 |
| Clinics | 10 | 10 |
| Encounters per clinic | 40 | 4 |
| Problem-list entries | 1,092 | 121 |
| Medication entries | 913 | 100 |
| Lab results | 1,500 | 144 |
| Distinct ICD-10-CM codes | 31 | 24 |
| Distinct medications | 43 | 35 |
| Encounters with ≥1 documented allergy | 121 | 14 |
| Age range | 2–89 years | 2–89 years |
| Encounter dates (synthetic) | 2025-01-06 to 2026-04-11 | — |

**Clinics (40 encounters each):** Internal Medicine, Family Medicine, Cardiology, Endocrinology, Pulmonology, Gastroenterology, Neurology, Orthopedics, Pediatrics, Psychiatry/Behavioral Health.

**Follow-up priority (full pack):** routine 212 · soon 117 · urgent 71
**Follow-up priority (free sample):** routine 13 · soon 15 · urgent 12

**Sex:** male 197 · female 203. **Age bands:** 0-17: 40 · 18-44: 90 · 45-64: 176 · 65+: 94.

**Most frequent problems:** Obesity, unspecified (E66.9, adults only) · Essential hypertension (I10) · Hyperlipidemia (E78.5) · Type 2 diabetes mellitus (E11.9) · GERD (K21.9).

**Formats:** JSONL (nested, canonical), CSV (flattened; nested lists stored as JSON strings), Parquet (nested, Zstandard).

## Record schema (preview)

| Field | Type | Description |
| :--- | :--- | :--- |
| `encounter_id` | string | `OEHR-0001` … `OEHR-0400` |
| `synthetic_patient_key` | string | `SYN-PT-0001` …; links the two encounters of longitudinal patients |
| `encounter_sequence` | integer | 1, or 2 for a patient's second encounter |
| `encounter_date` | string | Synthetic ISO date |
| `clinic`, `setting`, `visit_type` | string | Clinic, clinic setting, visit type |
| `demographics` | object | `age_years`, `sex`, `age_band`, `smoking_status`, `alcohol_use` |
| `chief_complaint` | string | Reason for visit |
| `vitals` | object | Temperature, heart rate, respiratory rate, blood pressure, SpO2, height, weight, BMI, BMI category, BP category |
| `problem_list` | list of objects | `problem`, `icd10_code`, `status`, `onset_year` |
| `medications` | list of objects | `medication`, `dose`, `route`, `frequency`, `indication` |
| `allergies` | list of objects | `allergen`, `reaction` (may be empty) |
| `labs` | list of objects | `test`, `value`, `unit`, `flag` (may be empty) |
| `problem_count`, `medication_count` | integer | List lengths |
| `assessment_summary` | string | Short clinician-style assessment |
| `follow_up_priority` | string | Target label: `routine`, `soon`, `urgent` |
| `follow_up_interval_days` | integer | Recommended follow-up interval consistent with the priority |
| `data_origin` | string | Always `synthetic` |

Full field definitions: [DATA_DICTIONARY.md](DATA_DICTIONARY.md).

## Example record (`OEHR-0037`, complete)

```json
{
  "encounter_id": "OEHR-0037",
  "synthetic_patient_key": "SYN-PT-0010",
  "encounter_sequence": 1,
  "encounter_date": "2025-10-22",
  "clinic": "Internal Medicine",
  "visit_type": "follow-up visit",
  "demographics": {
    "age_years": 74,
    "sex": "female",
    "age_band": "65+",
    "smoking_status": "never",
    "alcohol_use": "none"
  },
  "chief_complaint": "diabetes follow-up",
  "vitals": {
    "temperature_c": 36.8,
    "heart_rate_bpm": 81,
    "respiratory_rate_bpm": 14,
    "systolic_bp_mmhg": 128,
    "diastolic_bp_mmhg": 76,
    "spo2_percent": 97,
    "height_cm": 160.5,
    "weight_kg": 67.1,
    "bmi": 26.0,
    "bmi_category": "overweight",
    "bp_category": "elevated"
  },
  "problem_list": [
    {
      "problem": "Type 2 diabetes mellitus without complications",
      "icd10_code": "E11.9",
      "status": "active",
      "onset_year": 2013
    },
    {
      "problem": "Hyperlipidemia, unspecified",
      "icd10_code": "E78.5",
      "status": "active",
      "onset_year": 2025
    }
  ],
  "medications": [
    {
      "medication": "glipizide",
      "dose": "5 mg",
      "route": "oral",
      "frequency": "once daily",
      "indication": "Type 2 diabetes mellitus without complications"
    }
  ],
  "allergies": [],
  "labs": [],
  "follow_up_priority": "routine"
}
```

## Quickstart

```bash
pip install -r requirements.txt
python examples/quickstart.py
python examples/baseline_followup_priority.py
# scripts/validate_dataset.py is included in the download bundles
```

```python
import json
rows = [json.loads(l) for l in open("sample/outpatient_ehr_encounters_sample.jsonl")]
print(len(rows), rows[0]["problem_list"][0]["icd10_code"])
```

- `examples/quickstart.py` loads JSONL, CSV or Parquet and prints clinic, priority, problem and medication summaries plus one record (standard library only for JSONL/CSV).
- `examples/baseline_followup_priority.py` builds tabular features and compares a majority-class baseline, multinomial logistic regression and a random forest on predicting `follow_up_priority`. On the full pack (stratified 75/25 split, seed 42): majority baseline accuracy 0.53 / macro-F1 0.23; logistic regression 0.59 / 0.57; random forest 0.81 / 0.76. The most important random-forest features are systolic and diastolic blood pressure, problem count, age and HbA1c.

## Free sample vs full paid pack

| | Free sample | Full pack |
| :--- | :--- | :--- |
| Encounters | 40 (10%) | 400 |
| Clinics | all 10 (4 each) | all 10 (40 each) |
| Priority labels | all 3 present | all 3 present |
| Formats | JSONL, CSV, Parquet | JSONL, CSV, Parquet |
| Docs + example scripts | yes | yes |
| Generator script | no | yes |
| License | CC0 1.0 (public domain) | Indie/Researcher or Commercial/Team (see LICENSE_COMMERCIAL.txt in the paid pack) |
| Where | Kaggle / GitHub | [muhammadumer.com/products](https://muhammadumer.com/products/) |

## Generation and limitations (summary)

Records are composed deterministically (seed 20261228) from authored clinic-specific templates, with bounded randomization of age, sex, body size, social history, problems, medications, allergies, vitals and labs. Vitals and labs are conditioned on the problems (for example higher blood pressure with hypertension, lower SpO2 with COPD, higher HbA1c with type 2 diabetes). Medications are chosen by indication and never conflict with a documented allergy. The follow-up priority label comes from a documented clinical urgency score plus small random jitter. See [METHODOLOGY_AND_LIMITATIONS.md](METHODOLOGY_AND_LIMITATIONS.md).

**Clinical disclaimer:** This dataset is 100% synthetic and intended for educational, research, and software-evaluation use only. It is not medical advice and must not be used for diagnosis, treatment, dosing, or clinical decision-making.

## Author and links

- Portfolio: [muhammadumer.com](https://muhammadumer.com)
- GitHub releases: [github.com/umer-dr/meddata-curator-releases](https://github.com/umer-dr/meddata-curator-releases)
- LinkedIn: [Muhammad Umer Ariyan](https://www.linkedin.com/in/muhammadumerariyan)
- X: [@umer_dr](https://x.com/umer_dr)
- Kaggle: [muhammadumerariyan](https://www.kaggle.com/muhammadumerariyan)

## Citation

```bibtex
@dataset{ariyan2026_outpatient_ehr_encounters,
  author    = {Muhammad Umer Ariyan},
  title     = {Synthetic Outpatient EHR Encounter Records (v1.0.1)},
  year      = {2026},
  publisher = {Astronaut Solutions},
  url       = {https://github.com/umer-dr/meddata-curator-releases}
}
```
