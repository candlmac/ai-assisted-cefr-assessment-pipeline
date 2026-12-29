# AI-Assisted CEFR Assessment Pipeline

A small human-in-the-loop workflow for building an English reading and contextual vocabulary test with generative AI: a structured prompt, rule-based checks and a documented revision.

**Main finding:** the raw AI output failed only one automated check, yet review still found weaknesses that the script cannot detect.

## Assessment context

| | |
|---|---|
| Learners | Turkish high school preparatory class (CEFR A2+ to B1) |
| Theme | Digital Habits of Teenagers |
| Skills | Reading and vocabulary in context |
| Format | 5 multiple-choice items and 1 short-answer question with an analytic rubric |
| Course | Measurement and Assessment in Education, final project (Task 3C) |
| Status | Not piloted |

## Workflow

```mermaid
flowchart LR
    A[Prompt v2] --> B[Gemini raw output]
    B --> C[Automated checks]
    C --> D[Review and revision]
    D --> E[Final test]
    E --> F[Automated checks again]
```

## Repository structure

| File | Purpose |
|---|---|
| `prompts.json` | Initial prompt (v1) and structured prompt (v2) |
| `gemini_raw_output.json` | Unedited Gemini output for prompt v2 |
| `final_assessment.md` | Revised test, answer key, rubric and sample feedback |
| `quality_checker.py` | Rule-based checks for the JSON draft and the Markdown test |
| `sample_ai_output.json` | Incomplete one-item sample, useful for seeing the checks raise flags. Not the source of the final test |

## Run the checks

Requires Python 3 (standard library only). Run from the repository root:

```bash
git clone https://github.com/candlmac/ai-assisted-cefr-assessment-pipeline.git
cd ai-assisted-cefr-assessment-pipeline
python quality_checker.py
python quality_checker.py sample_ai_output.json
```

## Results

| Check | Rule | Raw output | Final test |
|---|---|---|---|
| Word count | 220 to 260 | 225, pass | 233, pass |
| Multiple-choice items | 5 | 5, pass | 5, pass |
| Key balance | All of A to D used, none more than twice | pass | pass |
| Key length clue | Key no more than 1.25 times the longest distractor | pass | pass |
| Longest sentence | 25 words or fewer | 27, **flag** | 24, pass |
| Rationales | Present for every item | pass | pass |

Word count and item count come from the prompt. The sentence-length and option-length limits are project heuristics added after review; they are not CEFR rules.

## What changed after review

| Weakness in the raw output | Change | Reason |
|---|---|---|
| Item 5 tested *limit*, which Turkish also uses as a loanword | Tests *benefits* instead | Learners could answer from their first language, without the context |
| Item 2 could be guessed from general knowledge | New detail question on paragraph 1, with distractors from the text | The item should require reading |
| Item 1 distractors were weakly tied to the text | All options rewritten, including narrow details as distractors | Separates the main idea from single details |
| Item 3 distractors were too obvious | Options rewritten | Weak distractors make guessing easy |
| Two sentences had 25 and 27 words | Split or reworded | Reduce reading load at A2+ |
| Only selected-response items | Added Question 6 and a 4-criterion rubric | Shows how learners connect information in the text |

The two scores (items 1 to 5, and the rubric) are reported separately.

## Use of AI

- **Gemini** (model version not recorded) produced the raw draft from prompt v2 on 29 December 2026.
- **Claude** (Anthropic) suggested and drafted the revisions, updated the quality checker and drafted this README.
- **İsmet** ran the prompt, approved the changes and published the files.

An earlier 126-word draft of the test remains in the commit history. It was replaced because it did not meet the prompt specification.

## Limitations

- The test has **not been piloted**. There are no item statistics, reliability coefficients or cut scores.
- The CEFR level is a judgement. Vocabulary has not been checked against a graded word list.
- The results come from a single run of one model and may not be reproducible.
- The answer key is public, so the test should not be used for graded assessment as it is.
- A passed check does not show that an item is valid.

## Ethics

The project collects no student data. AI-generated material needs teacher review for accuracy, bias and level before classroom use. The sample feedback is illustrative and does not come from a real student.

## Author and license

İsmet. Released under the MIT License (see `LICENSE`).
