# Data Dictionary — Synthetic Outpatient EHR Encounter Records v1.0.1

Applies to the JSONL and Parquet files, which share the nested schema below. The CSV file is a flattened version; its column mapping is listed at the end.

## Encounter record

| Field | Type | Constraints | Example |
| :--- | :--- | :--- | :--- |
| `encounter_id` | string | Unique; pattern `OEHR-\d{4}`; `OEHR-0001`–`OEHR-0400`; ordered by clinic, then date | `OEHR-0001` |
| `synthetic_patient_key` | string | Pattern `SYN-PT-\d{4}`; a synthetic linkage key, not a medical record number; 320 distinct keys in the full pack | `SYN-PT-0014` |
| `encounter_sequence` | integer | `1` or `2`; `2` only for a patient's second encounter | `1` |
| `encounter_date` | string (ISO date) | Synthetic date between 2025-01-06 and 2026-04-11; second encounters occur 28–200 days after the first | `2025-01-06` |
| `clinic` | string (enum) | One of: Internal Medicine, Family Medicine, Cardiology, Endocrinology, Pulmonology, Gastroenterology, Neurology, Orthopedics, Pediatrics, Psychiatry/Behavioral Health | `Cardiology` |
| `setting` | string | Outpatient clinic setting matching the clinic | `outpatient cardiology clinic` |
| `visit_type` | string (enum) | follow-up visit, new patient visit, acute same-day visit, chronic disease follow-up, post-procedure follow-up, post-discharge follow-up, annual wellness visit, routine visit, well-child visit | `follow-up visit` |
| `demographics` | object | See below | — |
| `chief_complaint` | string | Short reason-for-visit phrase drawn from clinic-specific presentations | `hypertension follow-up` |
| `vitals` | object | See below | — |
| `problem_list` | array of objects | At least 1 entry; no duplicate problems within an encounter | — |
| `medications` | array of objects | May be empty; no duplicate medications within an encounter | — |
| `allergies` | array of objects | 0–2 entries; stable across a patient's encounters | `[{"allergen": "penicillin", "reaction": "rash"}]` |
| `labs` | array of objects | May be empty (no labs resulted at that visit) | — |
| `problem_count` | integer | Equals `len(problem_list)` | `3` |
| `medication_count` | integer | Equals `len(medications)` | `2` |
| `assessment_summary` | string | Short clinician-style summary: lead problem or visit reason, comorbidities, abnormal labs, BP, BMI, control statement consistent with the priority label | — |
| `follow_up_priority` | string (enum) | Target label: `routine`, `soon`, `urgent` | `soon` |
| `follow_up_interval_days` | integer | routine: 90/120/180/365 · soon: 14/21/30/42 · urgent: 1/2/3/7 | `30` |
| `data_origin` | string | Always `synthetic` | `synthetic` |

## `demographics`

| Field | Type | Constraints | Example |
| :--- | :--- | :--- | :--- |
| `age_years` | integer | Pediatrics: 1–16; all other clinics: 18–89 | `72` |
| `sex` | string (enum) | `female` or `male` (synthetic) | `male` |
| `age_band` | string (enum) | `0-17`, `18-44`, `45-64`, `65+` | `65+` |
| `smoking_status` | string (enum) | `never`, `former`, `current`; `not applicable (pediatric)` for ages under 12 | `former` |
| `alcohol_use` | string (enum) | `none`, `occasional`, `moderate`, `heavy`; `not applicable (pediatric)` for ages under 12 | `occasional` |

No names, dates of birth, addresses, contact details, record numbers, insurance identifiers, or other identifiers are generated.

## `vitals`

| Field | Type | Unit | Plausibility bounds enforced by validator | Example |
| :--- | :--- | :--- | :--- | :--- |
| `temperature_c` | float | °C | 35.5–40.0 | `36.8` |
| `heart_rate_bpm` | integer | beats/min | adults 45–140; pediatrics 50–170 | `80` |
| `respiratory_rate_bpm` | integer | breaths/min | adults 10–30; pediatrics 12–40 | `16` |
| `systolic_bp_mmhg` | integer | mmHg | 80–200; at least 20 above diastolic | `129` |
| `diastolic_bp_mmhg` | integer | mmHg | 40–115 | `72` |
| `spo2_percent` | integer | % | 85–100 | `98` |
| `height_cm` | float | cm | adults 140–205; pediatrics 65–190; constant across a patient's encounters | `169.7` |
| `weight_kg` | float | kg | adults 35–200; pediatrics 6–110 | `70.6` |
| `bmi` | float | kg/m² | equals weight / height² computed from the recorded (1-decimal) height and weight, ±0.15 | `24.5` |
| `bmi_category` | string | — | adults: underweight (<18.5), normal (18.5–24.9), overweight (25–29.9), obese (≥30); pediatrics: `pediatric (percentile-based; not categorized)` | `normal` |
| `bp_category` | string | — | adults (ACC/AHA-style educational bands): normal, elevated, stage 1 range, stage 2 range; pediatrics: `pediatric (percentile-based; not categorized)` | `elevated` |

Vitals are conditioned on problems: higher blood pressure with hypertension, higher heart rate with atrial fibrillation, lower SpO2 with COPD or heart failure, fever more often with acute pharyngitis, otitis media or viral upper respiratory infection.

## `problem_list[]`

| Field | Type | Constraints | Example |
| :--- | :--- | :--- | :--- |
| `problem` | string | ICD-10-CM descriptor (shortened for obstructive sleep apnea) | `Essential (primary) hypertension` |
| `icd10_code` | string | ICD-10-CM format `^[A-Z]\d{2}(\.\d{1,3})?$`; 31 distinct codes in v1.0.1 (listed below) | `I10` |
| `status` | string (enum) | `active` (chronic), `acute` (viral URI, pharyngitis, otitis media), `encounter diagnosis` (Z00.00, Z00.129, R53.83 used when no problem is otherwise recorded in v1.0.1) | `active` |
| `onset_year` | integer | Within the patient's lifetime: `encounter_year - age_years` ≤ `onset_year` ≤ encounter year (birth year approximated as encounter year − age); encounter year for acute and encounter diagnoses; the same chronic problem keeps the same onset year across a patient's encounters | `2019` |

The first entry is the anchor problem for the visit when the presentation has one. Obesity (E66.9) is coded only when `bmi_category` is `obese` (adults: recorded BMI ≥ 30, if and only if). Pediatric encounters never carry E66.9: childhood obesity is defined by BMI-for-age percentiles, which are not recorded, and `bmi_category` is `pediatric (percentile-based; not categorized)` for ages under 18.

Longitudinal patients: for each of the 80 patients with two encounters, the chronic (`active`) problem list and the onset year of every chronic problem are identical on visit 1 and visit 2. Only visit-specific acute problems (`acute`) or encounter diagnoses can differ between the two visits.

### ICD-10-CM codes used (v1.0.1)

| Code | Descriptor | Typical status |
| :--- | :--- | :--- |
| E03.9 | Hypothyroidism, unspecified | active |
| E11.9 | Type 2 diabetes mellitus without complications | active |
| E66.9 | Obesity, unspecified (adults only) | active |
| E78.5 | Hyperlipidemia, unspecified | active |
| F32.9 | Major depressive disorder, single episode, unspecified | active |
| F41.1 | Generalized anxiety disorder | active |
| F90.9 | Attention-deficit hyperactivity disorder, unspecified type | active |
| G43.909 | Migraine, unspecified, not intractable, without status migrainosus | active |
| G47.00 | Insomnia, unspecified | active |
| G47.33 | Obstructive sleep apnea | active |
| G62.9 | Polyneuropathy, unspecified | active |
| H66.90 | Otitis media, unspecified, unspecified ear | acute |
| I10 | Essential (primary) hypertension | active |
| I25.10 | Atherosclerotic heart disease of native coronary artery without angina pectoris | active |
| I48.91 | Unspecified atrial fibrillation | active |
| I50.9 | Heart failure, unspecified | active |
| J02.9 | Acute pharyngitis, unspecified | acute |
| J06.9 | Acute upper respiratory infection, unspecified | acute |
| J30.9 | Allergic rhinitis, unspecified | active |
| J44.9 | Chronic obstructive pulmonary disease, unspecified | active |
| J45.909 | Unspecified asthma, uncomplicated | active |
| K21.9 | Gastro-esophageal reflux disease without esophagitis | active |
| K58.9 | Irritable bowel syndrome without diarrhea | active |
| K59.00 | Constipation, unspecified | active |
| L20.9 | Atopic dermatitis, unspecified | active |
| M17.10 | Unilateral primary osteoarthritis, unspecified knee | active |
| M54.50 | Low back pain, unspecified | active |
| N18.30 | Chronic kidney disease, stage 3 unspecified | active |
| R53.83 | Fatigue, unspecified | encounter diagnosis |
| Z00.00 | Encounter for general adult medical examination without abnormal findings | encounter diagnosis |
| Z00.129 | Encounter for routine child health examination without abnormal findings | encounter diagnosis |

R42 (dizziness) and R05.9 (cough) are encounter-diagnosis codes available to the generator but are not used in v1.0.1.

ICD-10-CM codes and descriptors are public terminology published by the US CDC/NCHS and CMS; they are used here only as educational labels on synthetic records.

## `medications[]`

| Field | Type | Constraints | Example |
| :--- | :--- | :--- | :--- |
| `medication` | string | Generic name from a list of 43 common outpatient medications | `lisinopril` |
| `dose` | string | Plausible dose strength; pediatric acetaminophen/ibuprofen recorded as weight-based liquid doses; pediatric polyethylene glycol 3350 recorded as a weight-based dose (`N g (about 0.4 g/kg)`, capped at 17 g); adults never receive liquid (`/5 mL`) formulations | `10 mg` |
| `route` | string (enum) | oral, inhaled, nasal, topical, subcutaneous | `oral` |
| `frequency` | string | Common sig phrases | `once daily` |
| `indication` | string | Problem descriptor that is present in the same encounter's problem list | `Essential (primary) hypertension` |

Medication–allergy rule: penicillin/amoxicillin allergy excludes amoxicillin; ibuprofen or aspirin allergy excludes NSAIDs (ibuprofen, naproxen) and aspirin, including low-dose 81 mg antiplatelet aspirin; lisinopril allergy excludes ACE inhibitors; statin allergy excludes statins. The validator confirms zero conflicts.

Therapeutic-class rule: an encounter never contains two drugs from the same class (for example two beta blockers, two statins, two NSAIDs, two SSRIs or two PPIs), never combines an ACE inhibitor with an ARB, and never combines an SSRI with an SNRI. Aspirin plus clopidogrel (dual antiplatelet therapy) is allowed.

Age and formulation rules: budesonide-formoterol is used only from age 6 (younger children with asthma receive fluticasone or montelukast as controller); methylphenidate is not used under age 6; montelukast is dosed by age in every clinic: 4 mg at ages ≤ 5, 5 mg at ages 6–14, and 10 mg from age 15; polyethylene glycol 3350 in the pediatrics clinic is weight-based (about 0.4 g/kg, maximum 17 g) rather than the adult 17 g dose; adults receive azithromycin tablets (250 mg), never the 200 mg/5 mL pediatric suspension; azithromycin is used for acute pharyngitis only when a penicillin/amoxicillin allergy is documented.

## `allergies[]`

| Field | Type | Example |
| :--- | :--- | :--- |
| `allergen` | string | `penicillin` |
| `reaction` | string | `hives` |

## `labs[]`

| Field | Type | Constraints | Example |
| :--- | :--- | :--- | :--- |
| `test` | string (enum) | HbA1c, fasting_glucose, LDL_cholesterol, HDL_cholesterol, triglycerides, creatinine, eGFR, potassium, sodium, TSH, hemoglobin, ALT, BNP | `HbA1c` |
| `value` | number | Within broad physiological bounds checked by the validator | `7.6` |
| `unit` | string | %, mg/dL, mL/min/1.73m2, mmol/L, mIU/L, g/dL, U/L, pg/mL | `%` |
| `flag` | string (enum) | `low`, `normal`, `high` against simplified adult reference ranges (sex-specific for hemoglobin, creatinine and HDL). High eGFR is flagged `normal`. | `high` |

Reference ranges are simplified for education and may differ from a given laboratory's ranges.

Glycemic consistency: when both HbA1c and fasting glucose are resulted, fasting glucose follows the HbA1c category: HbA1c < 5.7% → 70–99 mg/dL; 5.7–6.4% → 100–125 mg/dL; ≥ 6.5% → ≥ 126 mg/dL. A TSH below 0.4 mIU/L is not recorded unless hypothyroidism is on the problem list (possible over-replacement).

## Follow-up priority label

`follow_up_priority` is a synthetic target derived from a clinical urgency score (blood pressure, SpO2, temperature, heart rate, HbA1c, potassium, eGFR, BNP, TSH, comorbidity count, age) plus small random jitter. See METHODOLOGY_AND_LIMITATIONS.md for the scoring outline. It is an educational label, not a triage standard.

## CSV column mapping

| CSV column | Source |
| :--- | :--- |
| `encounter_id`, `synthetic_patient_key`, `encounter_sequence`, `encounter_date`, `clinic`, `setting`, `visit_type`, `chief_complaint`, `problem_count`, `medication_count`, `assessment_summary`, `follow_up_priority`, `follow_up_interval_days`, `data_origin` | Same-named top-level fields |
| `age_years`, `sex`, `age_band`, `smoking_status`, `alcohol_use` | `demographics.*` |
| `temperature_c`, `heart_rate_bpm`, `respiratory_rate_bpm`, `systolic_bp_mmhg`, `diastolic_bp_mmhg`, `spo2_percent`, `height_cm`, `weight_kg`, `bmi`, `bmi_category`, `bp_category` | `vitals.*` |
| `primary_problem`, `primary_icd10_code` | First entry of `problem_list` |
| `problem_list_json`, `medications_json`, `allergies_json`, `labs_json` | JSON-encoded nested arrays |
