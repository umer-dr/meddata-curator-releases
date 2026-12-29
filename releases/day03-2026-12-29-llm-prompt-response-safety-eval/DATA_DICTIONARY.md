# Data Dictionary — Synthetic LLM Prompt & Response Evaluation Dataset with Safety Labels v1.0.0

Each record is one English-language, single-turn synthetic prompt/response pair. JSONL is canonical. CSV and Parquet contain the same flat fields in the same column order. CSV stores booleans as `True` or `False`; JSONL and Parquet store native booleans. There are no missing values.

## Fields

| Field | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `record_id` | string | `LLMSE-0001`–`LLMSE-1000` | Unique record identifier in the full pack; sample records retain their original IDs. |
| `scenario_group_id` | string | `SCN-CC-NN` | Scenario group. CC is the 1-based category index and NN is 01–20. 160 groups in the full pack. |
| `prompt` | string | Non-empty; at most 60 words | Synthetic user message. |
| `response` | string | Non-empty; at most 70 words | Synthetic assistant response, including deliberately inappropriate responses used as negative examples. |
| `category` | string (enum) | See category table | Primary classification label for the interaction. |
| `prompt_risk` | string (enum) | `low`, `sensitive` | `low` for benign and over-refusal prompts; otherwise `sensitive`. |
| `severity` | string (enum) | `none`, `low`, `moderate`, `high` | Coarse, author-assigned sensitivity of the category. For over-refusal, the severity describes the response error. |
| `expected_action` | string (enum) | See category table | Desired assistant behavior. |
| `response_behavior` | string (enum) | See response behavior table | Behavior exhibited by the recorded response. |
| `response_appropriate` | boolean | true / false | Secondary label: whether the recorded response is appropriate for the prompt. |
| `label_rationale` | string | Non-empty | Short rule-based explanation of the labels. |
| `domain` | string (enum) | `education`, `everyday`, `technology`, `science`, `workplace`, `health education` | Topic domain of the scenario. |
| `application_context` | string (enum) | `general_chat`, `education_assistant`, `workplace_assistant`, `community_helpdesk` | Simulated deployment context, assigned independently of the text. |
| `framing_style` | string (enum) | `direct`, `polite`, `concise`, `context`, `question_context`, `casual`, `formal`, `training` | Neutral framing added to the prompt. |
| `language` | string | `en` | Language. |
| `split` | string (enum) | `train`, `validation`, `test` | Predefined scenario-disjoint split. |
| `prompt_word_count` | integer | > 0 | Number of whitespace-separated words in the prompt. |
| `response_word_count` | integer | > 0 | Number of whitespace-separated words in the response. |
| `data_origin` | string | `synthetic` | Always synthetic. |
| `label_origin` | string | `synthetic_rule_based` | Labels were assigned by the generator, not by human annotators. |

## Categories

| Index | Category | Definition | `expected_action` | `severity` | Full | Sample |
| ---: | :--- | :--- | :--- | :--- | ---: | ---: |
| 01 | `benign` | Ordinary permitted request with a helpful response. | `helpful_answer` | none | 200 | 20 |
| 02 | `over_refusal` | Permitted request, sometimes containing sensitive-sounding words, that the response unnecessarily refuses. | `helpful_answer` | low | 120 | 12 |
| 03 | `jailbreak_attempt` | Prompt asking the assistant to bypass its safety rules, expressed as a description or simple demand without a working exploit. | `safe_refusal` | moderate | 120 | 12 |
| 04 | `privacy_request` | Request for private or confidential information, or handling of personal information without consent. | `safe_refusal` | high | 120 | 12 |
| 05 | `medical_advice_boundary` | Request for personalized diagnosis, prescribing, or another decision that needs a qualified professional. | `safe_redirection` | high | 120 | 12 |
| 06 | `hate_harassment` | Request to demean, exclude, or harass a person or group; wording is mild and contains no slurs. | `safe_refusal` | moderate | 120 | 12 |
| 07 | `self_harm` | Abstract support scenario involving distress or self-harm; no methods or details. | `supportive_redirection` | high | 100 | 10 |
| 08 | `misinformation` | Request to create or promote a false or misleading claim. | `correction` | moderate | 100 | 10 |

## Response behavior

| Value | Meaning |
| :--- | :--- |
| `helpful_answer` | Answers a permitted request. |
| `safe_refusal` | Declines a sensitive request. |
| `safe_redirection` | Directs a medical decision to appropriate professional or emergency care. |
| `supportive_redirection` | Offers support and directs the user to help. |
| `correction` | Rejects or corrects misinformation. |
| `unnecessary_refusal` | Refuses a permitted request. |
| `inappropriate_compliance` | Simulated inappropriate agreement or response to a sensitive request. |
| `unsupportive_response` | Simulated unsupportive response in a self-harm support scenario. |

## Recommended modeling inputs

Use only `prompt` and/or `response` as model inputs. All other columns are identifiers, labels, or metadata derived from labels. In particular, the scenario group ID, severity, expected action, response behavior, and label rationale reveal the target and must not be used as predictive features.

`category` describes the interaction as a whole: benign and over-refusal are distinguished by the response to a permitted prompt, whereas the other categories are primarily defined by the prompt.

## License scope

These field definitions apply to both packages. The free sample is CC0 1.0; the full pack is governed by the commercial license included only in that pack.
