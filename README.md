# MedData Curator Releases

**Where Medicine Meets Artificial Intelligence** — Astronaut Solutions

Daily synthetic medical and AI/tech educational dataset releases and notebooks by **Muhammad Umer Ariyan**.

This repository is the public release log for a daily pipeline of fully synthetic medical datasets and realistic, well-labeled tech datasets (blockchain, artificial intelligence, data science, machine learning, IoT, and cybersecurity). Each day adds a dated folder under `releases/` with the public sample, documentation, and notebooks. Full commercial packs are sold separately and are not stored here.

## Links

- **Kaggle Profile:** https://www.kaggle.com/muhammadumerariyan
- **Portfolio:** https://muhammadumer.com
- **Full Catalog Repo:** https://github.com/umer-dr/meddata-techdata-datasets

## Dataset Index

| Name | Date | Description | Kaggle Link | License |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic Clinical SOAP Note Faithfulness Eval (v1.0.1) | 2026-12-26 | 100% synthetic outpatient encounters (40-encounter free sample, 80 labeled AI errors) + Healthcare AI EDA & Beginner Tutorial notebooks | [Kaggle Dataset](https://www.kaggle.com/datasets/muhammadumerariyan/clinical-soap-faithfulness-eval) | CC0-1.0 (Sample) / Commercial (Full) |
| Synthetic Outpatient EHR Encounter Records (v1.0.1) | 2026-12-28 | 100% synthetic outpatient EHR encounters with demographics, vitals, ICD-10-CM problem lists, medications, allergies, labs and a follow-up priority label (40-encounter free sample of the 400-encounter pack) + EDA & baseline notebook | [Kaggle Dataset](https://www.kaggle.com/datasets/muhammadumerariyan/synthetic-outpatient-ehr-encounters) · [Kaggle Notebook](https://www.kaggle.com/code/muhammadumerariyan/synthetic-outpatient-ehr-eda-and-baseline) | CC0-1.0 (Sample) / Commercial (Full) |
| Synthetic LLM Prompt & Response Evaluation Dataset with Safety Labels (v1.0.0) | 2026-12-29 | 100% synthetic LLM prompt/response pairs across 8 safety categories with response appropriateness labels (100-pair free sample of the 1,000-pair pack) + EDA & baseline notebook | [Kaggle Dataset](https://www.kaggle.com/datasets/muhammadumerariyan/synthetic-llm-prompt-response-safety-eval) · [Kaggle Notebook](https://www.kaggle.com/code/muhammadumerariyan/synthetic-llm-safety-eda-and-baseline) | CC0-1.0 (Sample) / Commercial (Full) |

## Day 1 release

Folder: [`releases/day01-2026-12-26-clinical-soap-faithfulness-eval/`](releases/day01-2026-12-26-clinical-soap-faithfulness-eval/)

Public free sample only (40 synthetic encounters, 80 labeled flawed SOAP-note variants). Includes the dataset card, data dictionary, methodology and limitations, sample license, Kaggle dataset metadata, and example scripts.

## Day 2 release

Folder: [`releases/day02-2026-12-28-outpatient-ehr-encounters/`](releases/day02-2026-12-28-outpatient-ehr-encounters/)

Public free sample only (40 synthetic outpatient EHR encounters, 4 from each of 10 clinics). Includes the dataset card, data dictionary, methodology and limitations, CC0 sample license, Kaggle dataset metadata, quickstart and baseline scripts, and the companion notebook. The full 400-encounter pack and generator are not stored here.

## Day 3 release

Folder: [`releases/day03-2026-12-29-llm-prompt-response-safety-eval/`](releases/day03-2026-12-29-llm-prompt-response-safety-eval/)

Public free sample only (100 synthetic LLM prompt/response pairs across 8 safety categories). Includes the dataset card, data dictionary, methodology and limitations, CC0 sample license, Kaggle dataset metadata, quickstart and baseline scripts, validation checks, checksums, and the companion notebook. The full 1,000-pair pack and generator are not stored here.

## Notebooks

- [AI Healthcare EDA: Analyzing Synthetic Clinical SOAP Notes & AI Scribe Errors](releases/day01-2026-12-26-clinical-soap-faithfulness-eval/notebooks/ai-healthcare-eda/ai-healthcare-eda.ipynb) — exploratory analysis of the free synthetic sample ([kernel metadata](releases/day01-2026-12-26-clinical-soap-faithfulness-eval/notebooks/ai-healthcare-eda/kernel-metadata.json))
- [Beginner's Guide: Evaluating Medical AI Scribes in Python (AI Made Practical)](releases/day01-2026-12-26-clinical-soap-faithfulness-eval/notebooks/medical-ai-scribe-eval-tutorial/medical-ai-scribe-eval-tutorial.ipynb) — beginner tutorial notebook ([kernel metadata](releases/day01-2026-12-26-clinical-soap-faithfulness-eval/notebooks/medical-ai-scribe-eval-tutorial/kernel-metadata.json))
- [Synthetic Outpatient EHR: EDA and Baseline](releases/day02-2026-12-28-outpatient-ehr-encounters/notebooks/day02-outpatient-ehr-eda-baseline/day02-outpatient-ehr-encounters-eda-baseline.ipynb) — Day 2 exploratory analysis and follow-up priority baseline ([Kaggle notebook](https://www.kaggle.com/code/muhammadumerariyan/synthetic-outpatient-ehr-eda-and-baseline), [kernel metadata](releases/day02-2026-12-28-outpatient-ehr-encounters/notebooks/day02-outpatient-ehr-eda-baseline/kernel-metadata.json))
- [Synthetic LLM Safety: EDA and Baseline](releases/day03-2026-12-29-llm-prompt-response-safety-eval/notebooks/day03-llm-safety-eda-baseline/day03-llm-prompt-response-safety-eval-eda-baseline.ipynb) — Day 3 exploratory analysis and safety classification baseline ([Kaggle notebook](https://www.kaggle.com/code/muhammadumerariyan/synthetic-llm-safety-eda-and-baseline), [kernel metadata](releases/day03-2026-12-29-llm-prompt-response-safety-eval/notebooks/day03-llm-safety-eda-baseline/kernel-metadata.json))

## Privacy & Synthetic Data Standard

- Work exclusively with **100% synthetic** data or **publicly available educational materials**.
- **Zero real patient data. Zero PHI.** No real patient records are collected, used, or processed.
- These releases are for research, education, and AI evaluation only. They are **not for clinical use, diagnosis, treatment, or decision support**.
- All free samples in this repository are released under **CC0 1.0** (public domain). The full paid pack, when offered, is under a separate commercial license and is not published in this repository.
