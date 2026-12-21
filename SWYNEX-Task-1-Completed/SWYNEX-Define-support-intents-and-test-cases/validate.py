#!/usr/bin/env python3
"""Reproducible rule-based validation for the fictional SWYNEX practice dataset."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "input" / "practice-data.csv"
OUT = ROOT / "outputs" / "full-dataset-audit.csv"

def decide(row):
    required = ("case_id", "intent", "question", "reference_answer", "expected_action")
    if any(not str(row.get(k, "")).strip() for k in required):
        return "abstain", "Required input is missing; request the missing information."
    actions = {
        "password reset": "answer",
        "billing question": "route to support",
        "unknown request": "abstain",
    }
    action = actions.get(row["intent"])
    if action is None:
        return "abstain", "Unknown intent; no verified response is available."
    if row["intent"] == "unknown request":
        return "abstain", row["reference_answer"]
    return action, row["reference_answer"]

def main():
    with SOURCE.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise SystemExit("ERROR: practice dataset is empty.")
    required = {"case_id", "intent", "question", "reference_answer", "expected_action"}
    if not required.issubset(rows[0]):
        raise SystemExit("ERROR: required columns are missing.")
    audit = []
    for row in rows:
        observed, response = decide(row)
        audit.append({
            "case_id": row["case_id"],
            "intent": row["intent"],
            "expected_action": row["expected_action"],
            "observed_action": observed,
            "result": "PASS" if observed == row["expected_action"] else "FAIL",
            "observed_response": response,
        })
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(audit[0]))
        writer.writeheader()
        writer.writerows(audit)
    passed = sum(r["result"] == "PASS" for r in audit)
    print(f"Records checked: {len(audit)}")
    print(f"Passed: {passed}")
    print(f"Failed: {len(audit)-passed}")
    print(f"Audit saved to: {OUT.relative_to(ROOT)}")
    if passed != len(audit):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
