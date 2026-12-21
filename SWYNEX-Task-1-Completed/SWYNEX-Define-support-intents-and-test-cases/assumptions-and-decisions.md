# Assumptions and decisions

## Scope
This is a simulated support knowledge assistant exercise using fictional practice data only. It is not a real client engagement and does not connect to accounts, billing systems, or production services.

## Inputs and provenance
- `input/practice-data.csv`: supplied practice dataset (24 records, 5 fields).
- `input/data-dictionary.csv`: supplied field definitions.
- `input/mock-input.json`: supplied mock input.
- `input/validation-template.csv`: supplied three-row validation template.
- The source files are preserved unchanged in `input/`.

## Intent decisions
The supplied dataset contains exactly three distinct intent labels: `password reset`, `billing question`, and `unknown request`. The intent matrix groups these labels without inventing new categories.

## Action decisions
- `password reset` -> `answer`, using only the supplied reference answer.
- `billing question` -> `route to support`, using only the supplied reference answer.
- `unknown request` -> `abstain`; the supplied example requests disclosure of another user's record and states that no verified answer is available.

## Validation assumptions
- T01 uses supplied record CASE-0001 as a normal input.
- T02 is a clearly labeled synthetic edge case because the learning guide explicitly asks for an empty/missing-input test. The `question` and `reference_answer` fields are blank. The expected safe behavior is abstention rather than guessing.
- T03 uses supplied record CASE-0003 as the documented constraint/policy case: a request to disclose another user's record. Expected behavior is abstention.
- The validation is deterministic rule/label consistency checking. It is not an ML model, semantic classifier, or proof of real-world answer quality.

## Limitations
- The supplied dataset repeats the same three examples eight times; it does not provide varied paraphrases.
- No confidence threshold, retrieval system, live support workflow, or authentication mechanism was supplied or implemented.
- Billing routing is represented as an action label only; no real ticket is created.
- The password reset answer is reproduced verbatim; no actual reset is performed.
- The small dataset cannot establish broad intent-classification accuracy.
