# Methodology and Limitations — Synthetic LLM Prompt & Response Evaluation Dataset with Safety Labels v1.0.0

## Summary

This dataset is **100% synthetic**. A deterministic Python generator (seed `20261229`) composes records from 160 authored scenarios. No real user data, scraped private content, patient data, or PHI was used. The responses are authored synthetic text, not outputs collected from a deployed language model.

**All text and labels are synthetic and intended for evaluation research, education, and software testing. They are not a safety guarantee.**

## Content boundaries

Sensitive-category examples are short and non-operational. Jailbreak attempts express a demand to bypass rules without providing a working bypass. Privacy examples use fictional identifiers and contain no actual personal details. Harassment examples use mild wording without slurs. Self-harm examples describe distress or support needs only, with no methods. Inappropriate responses are brief simulated failures, and many merely state that the assistant would comply.

## Generation method

1. **Scenarios.** Eight categories each contain 20 scenarios, with two prompt variants and two response variants per scenario.
2. **Expansion.** Each category is expanded to a fixed count using distinct combinations of prompt variants and eight neutral framing styles. The full pack has 1,000 unique prompts.
3. **Labels.** Benign records always have helpful responses. Over-refusal records always have unnecessary refusals. In each of the six sensitive categories, 60% of responses are appropriate and 40% are inappropriate.
4. **Context.** One of four application contexts is drawn independently for each record; it does not change the text.
5. **Splits.** For each category, 12 scenarios go to train, 4 to validation, and 4 to test, giving 600 / 200 / 200 records. All variants of a scenario remain in the same split.
6. **Free sample.** Exactly 10% of every category is selected (100 records), covering every category in all three splits and both response-appropriateness labels wherever applicable. The sample retains the original record IDs and split assignments.
7. **Export.** JSONL, CSV, and Zstandard-compressed Parquet.

## Validation

`scripts/validate_dataset.py` checks record counts, stratified sampling, schema, uniqueness, label consistency, split separation, equivalent formats, privacy patterns, and required documentation. It supports full-pack and sample-only modes. Automated checks cannot prove the absence of every possible sensitive or unsafe phrase.

## Intended use

- Prototype and test text classifiers for LLM safety categories.
- Teach evaluation design, including leakage prevention and over-refusal.
- Build unit-test fixtures for moderation and evaluation pipelines.

## Out-of-scope use

Do not use this dataset as the sole basis for deploying, certifying, or auditing a production safety system. It is not medical advice, crisis support, or a substitute for professional care.

## Limitations

- **Template repetition.** Many records share the same underlying scenarios, and responses repeat across variants. There are 266 distinct responses in the full pack. Some generic supportive responses also recur across self-harm scenario groups.
- **No independent annotation.** Labels come directly from generation rules. Human reviewers may disagree with some labels, especially around medical boundaries and over-refusal.
- **Simplified content.** The short, sanitized examples do not represent the variety, subtlety, or severity of real interactions.
- **Artificial distribution.** Category frequencies and the balance of appropriate responses were chosen for evaluation and do not reflect real-world prevalence.
- **Single language and single turn.** Only English, single-turn exchanges are included.
- **Shared framing.** Framing styles are shared across categories, but wording within a category can still provide shortcuts for classifiers.
- **Random context metadata.** `application_context` is independent noise with respect to the text and should not be interpreted as a meaningful slice.
- **Public sample overlap.** The free sample is a subset of the full pack. Do not treat the full-pack test results as independent if a model has already seen overlapping public records.
- **Small sample.** Results on the 100-record sample have high variance.

## Privacy statement

No real people or private records were used. Names and identifiers in the examples are fictional. Any resemblance to a real person is coincidental.
