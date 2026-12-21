# SWYNEX Task 1 — Define support intents and test cases

## Project overview
A reproducible, rule-based demonstration for the fictional Support Knowledge Assistant. The work groups the supplied questions by intent, defines the expected response behavior, and validates normal, missing-input, and constraint-violation cases.

## Deliverables
- `outputs/intent-matrix.csv` — required intent matrix.
- `outputs/validation-results.csv` — three required test cases with expected result, observed result, pass/fail, and evidence.
- `outputs/full-dataset-audit.csv` — audit of all 24 supplied records.
- `assumptions-and-decisions.md` — input provenance, decisions, assumptions, and limitations.
- `validate.py` — reproducible validation script.
- `run-log.txt` — observed run summary.
- `input/` — unchanged copies of the supplied source files.

## Tools and setup
- Python 3 (standard library only; no external packages required).
- Run from this repository directory:
  ```bash
  python validate.py
  ```
- The script reads `input/practice-data.csv` and regenerates `outputs/full-dataset-audit.csv`.

## Workflow (original to output)
1. Preserve the supplied CSV/JSON files in `input/`.
2. Read the data dictionary and confirm the five source columns.
3. Group the 24 records by their existing `intent` values.
4. Map each supplied intent to its supplied `expected_action` and reference answer.
5. Run three validations: normal supplied input, synthetic missing-input input, and supplied constraint-violation input.
6. Audit all 24 supplied records and save results in `outputs/`.

## Validation result
See `outputs/validation-results.csv` for detailed evidence. The deterministic checks produced 3/3 passing validation cases and 24/24 matching actions in the supplied practice dataset. These results verify consistency with the supplied labels and documented rules; they do not measure the accuracy of a trained AI model.

## Data safety
Only fictional supplied practice data and one clearly labeled synthetic missing-input test are used. No credentials, personal records, production accounts, or external customer data are included.

## Limitations
See `assumptions-and-decisions.md`. In particular, the source contains only three repeated example patterns, so the result should not be represented as a production-ready assistant or as generalized NLP model performance.
