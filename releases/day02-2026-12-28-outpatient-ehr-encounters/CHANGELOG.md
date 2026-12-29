# Changelog

## v1.0.1 — 2026-12-29 (QC patch)
- Fixed aspirin allergy handling: a documented aspirin (or ibuprofen) allergy now excludes aspirin, including 81 mg antiplatelet aspirin, as well as NSAIDs. Generator, validator and companion notebook updated.
- Bounded chronic onset years to the patient's lifetime (encounter year − age ≤ onset year ≤ encounter year).
- Pediatric encounters no longer carry obesity (E66.9); adult E66.9 is coded only when `bmi_category` is `obese`, consistently across visits.
- Chronic problem lists and onset years are now identical across both visits of every two-visit patient.
- Removed duplicate or conflicting drug classes (ACE inhibitor + ARB, dual beta blockers, dual statins, dual NSAIDs, SSRI/SNRI combinations).
- Montelukast is now dosed by age in every clinic (4 mg at ages 2–5, 5 mg at ages 6–14, 10 mg from age 15): 8 adult encounters (ages 25–76; OEHR-0162 in the free sample) that carried the 4 mg or 5 mg dose were corrected to 10 mg. The validator's montelukast age-dose check now runs for all encounters, not only the Pediatrics clinic. No record counts changed.
- Age-appropriate formulations: budesonide-formoterol only from age 6, weight-based pediatric polyethylene glycol 3350, azithromycin tablets for adults; azithromycin for pharyngitis only with penicillin allergy.
- Made fasting glucose consistent with the HbA1c category and removed suppressed TSH without a thyroid diagnosis.
- Documented every ICD-10-CM code used (including R53.83) in DATA_DICTIONARY.md; replaced product-link placeholders with https://muhammadumer.com/products/.
- Free-sample bundle now ships a sample-only validation report.
- Validation suite expanded from 26 to 33 checks (30 in sample-only mode).
- Regenerated deterministically with the same seed. Counts changed: 1,092 problem entries, 913 medication entries, 1,500 lab results, 31 ICD-10-CM codes, 43 medications.

## v1.0.0 — 2026-12-28
- Initial release (Day 2 of the daily dataset pipeline).
- 400 fully synthetic outpatient EHR encounters from 320 synthetic patients across 10 clinics.
- 40-encounter stratified free sample (4 per clinic).
- JSONL, CSV and Parquet exports; quickstart loader; follow-up priority baseline; validation suite (26 checks).
