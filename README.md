# SWYNEX Task 1 – Define Support Intents and Test Cases

## Project Overview
This project focuses on identifying customer support intents, defining expected actions, and validating support requests using a sample dataset.

## Objectives
- Identify and group support requests by intent.
- Define expected responses and actions.
- Validate normal, missing, and restricted inputs.
- Generate validation results and an audit report.

## Support Intents

| Intent | Expected Action |
|---|---|
| Password Reset | Answer |
| Billing Question | Route to Support |
| Unknown Request | Abstain |

## Project Structure

```text
SWYNEX-Task-1/
├── input/
├── outputs/
├── validate.py
├── README.md
├── assumptions-and-decisions.md
├── run-log.txt
└── submission-explanation.md
```

## Validation
The Python validation script checks the supplied dataset against the expected actions.

- Test cases passed: 3/3
- Dataset records checked: 24
- Action consistency checks passed: 24/24

## How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python validate.py
```

## Tools Used
- Python
- CSV
- JSON
- Visual Studio Code
- GitHub

## Note
This is a rule-based validation exercise using sample support data. It is not a trained machine learning model.

## Author
Kadali Surya Devi
