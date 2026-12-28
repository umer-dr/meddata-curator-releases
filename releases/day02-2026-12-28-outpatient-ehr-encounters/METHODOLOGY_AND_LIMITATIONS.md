# Methodology and Limitations — Synthetic Outpatient EHR Encounter Records v1.0.0

## Summary

This dataset is **100% synthetic**. It was produced by a deterministic Python generator (seed `20261228`) that composes records from authored, clinic-specific templates and bounded random draws. **No real patient data was collected, read, accessed, or transformed** at any stage. No generative model was trained on patient records.

## Generation method

1. **Patients.** For each of 10 outpatient clinics, 32 synthetic patients are created (320 total). 8 patients per clinic have two encounters, giving 40 encounters per clinic and 400 encounters overall. Patient-level attributes (age, sex, height, baseline weight, smoking, alcohol use, chronic problems, allergies) stay stable across a patient's encounters.
2. **Demographics.** Ages are drawn from clinic-adjusted distributions (for example older for cardiology, 1–16 years for pediatrics). Sex is drawn evenly. Smoking and alcohol categories are drawn from fixed proportions; COPD patients are current or former smokers; children under 12 are marked `not applicable (pediatric)`.
3. **Presentations.** Each encounter draws a clinic-specific presentation (chief complaint, optional anchor problem, visit types). Chronic problems are sampled from a clinic-specific comorbidity pool and the anchor problem is added if missing.
4. **Body size and obesity.** Height and weight are drawn to give realistic adult BMI spread; pediatric height and weight follow simple age trends. Adult obesity (E66.9) is coded exactly when the recorded BMI is ≥ 30. Weight-management consultations are constrained to BMI ≥ 27.
5. **Vitals.** Drawn from normal distributions whose means shift with problems (hypertension, atrial fibrillation, heart failure, COPD, asthma) and with acute febrile illness.
6. **Medications.** Chosen by indication from common outpatient drugs, with plausible doses, routes and frequencies; some chronic conditions receive two agents; about 8% of chronic problems are lifestyle-managed with no drug. Drugs conflicting with a documented allergy are excluded. Pediatric doses use age-appropriate strengths or weight-based liquid dosing.
7. **Labs.** Clinic- and problem-dependent panels; values shift with relevant conditions and treatments (for example lower LDL on statins, higher creatinine with CKD). Flags use simplified reference ranges.
8. **Problem coding.** Problems carry ICD-10-CM codes and descriptors. When an encounter has no problem otherwise recorded, an encounter diagnosis is used (Z00.00, Z00.129, R42, R05.9).
9. **Follow-up priority label.** A clinical urgency score adds points for blood pressure above goal, low SpO2, fever, very high or low heart rate, high HbA1c, abnormal potassium, low eGFR, high BNP, high TSH, multiple chronic problems, and age ≥ 80 (adult blood-pressure points are not applied to pediatric encounters). Small jitter of −0.5, 0 or +0.5 is added. Score + jitter < 1.0 → `routine`; < 2.5 → `soon`; otherwise `urgent`. The follow-up interval is drawn from priority-specific sets.
10. **Free sample.** 40 encounters (10%), 4 per clinic, chosen with a fixed seed so that all three priority labels are represented.
11. **Export.** JSONL (canonical nested), CSV (flattened), Parquet (nested, Zstandard).

## Validation

`scripts/validate_dataset.py` runs 26 automated checks and writes `validation_report.json`. v1.0.0 result: **26/26 checks passed**.

- Size and uniqueness: ≥ 400 full records, 10% sample, unique sequential IDs, no duplicate record content, key formats.
- Schema: exact keys at every level, non-empty text, `data_origin = synthetic`.
- Enumerations: clinics, sex, labels, social history, problem status, ICD-10-CM format, medication list, routes, allergens, lab tests/units/flags.
- Internal counts and no duplicate problems or medications within an encounter.
- Clinical plausibility: age ranges by clinic, age bands, vital-sign bounds, systolic–diastolic gap, BMI calculation, BMI and BP categories.
- Consistency: medication indications present in the problem list, obesity coding vs BMI, onset years, lab ranges, no duplicate labs.
- Safety: zero medication–allergy conflicts.
- Dates, sequences and follow-up intervals consistent with priority.
- Longitudinal consistency for patients with two encounters.
- Distributions: 40 encounters per clinic, each priority ≥ 12%, sex balance, all age bands present.
- Sample: subset of full pack, 4 per clinic, all labels present.
- Cross-format: JSONL, CSV and Parquet agree.
- Zero-PHI: pattern scans for emails, phone numbers, SSNs, URLs, street addresses, ZIP+4, honorific names, DOB/MRN mentions, and forbidden identifier fields.

## Limitations

- **Template-generated.** Records follow authored templates, so vocabulary and structure are more regular than real EHR data. Free-text is limited to short complaints and assessment summaries.
- **Simplified clinical logic.** Comorbidity patterns, medication choices and lab panels are simplified educational approximations, not guideline-complete care. Doses are illustrative and not weight-adjusted except as noted for pediatric liquids.
- **Labels are rule-derived.** `follow_up_priority` comes from a scoring rule plus jitter, so models trained on the structured fields partly recover that rule. Scores will be optimistic compared with real-world prioritization tasks, where labels reflect clinician judgment and outcomes.
- **Terminology.** ICD-10-CM codes are used as educational labels; coding specificity and sequencing do not follow official coding guidelines in every case.
- **Reference ranges** are simplified and not laboratory-specific. Pediatric BMI and blood pressure are not percentile-adjusted.
- **Population.** Distributions are not calibrated to any real population, health system, or country.
- **Longitudinal depth** is limited to at most two encounters per patient.

## Intended use

Education, research prototyping, tabular ML baselines, EHR data-engineering practice, software testing, and demonstrations. 

## Out-of-scope use

Not for clinical care, diagnosis, treatment, medication dosing, triage, or clinical decision support. Not a substitute for validated clinical datasets. Do not present the records as real patients.

## Privacy statement

All records are synthetic. Identifiers are limited to synthetic keys (`OEHR-####`, `SYN-PT-####`). Any resemblance to a real person is coincidental.
