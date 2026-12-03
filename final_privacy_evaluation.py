"""
Project: VeriTalent AI
Course: CMSC 495 - Computer Science Capstone
Author: Karen Miller
Role: Integration Lead
Date: December 3, 2026

Description:
Additional privacy evaluation for the Unit 8 final release
of VeriTalent AI.

Tests alternative personal identifier formats, combined PII
removal, preservation of technical qualifications, and known
limitations of the PII minimization service.

All applicant information is synthetic.
No external Gemini API requests are required.

This evaluation measures PII minimization, not complete
anonymization.
"""

import csv
from pathlib import Path

from backend.app.services.pii_service import minimize_pii


OUTPUT_DIRECTORY = Path(__file__).resolve().parent


# ============================================================
# SYNTHETIC PRIVACY TEST CASES
# ============================================================

TEST_CASES = [
    {
        "id": "PII-01",
        "scenario": "Alternative applicant name label",
        "input": "Full Name: Jordan Taylor",
        "removed": ["Jordan Taylor"],
        "preserved": ["[NAME REMOVED]"]
    },
    {
        "id": "PII-02",
        "scenario": "Alternative address label",
        "input": "Mailing Address: 123 Example Street, Norfolk, VA",
        "removed": ["123 Example Street, Norfolk, VA"],
        "preserved": ["[ADDRESS REMOVED]"]
    },
    {
        "id": "PII-03",
        "scenario": "Written date of birth",
        "input": "Birth Date: January 15, 1990",
        "removed": ["January 15, 1990"],
        "preserved": ["[DOB REMOVED]"]
    },
    {
        "id": "PII-04",
        "scenario": "International prefix on US telephone",
        "input": "Phone: +1 (757) 555-0142",
        "removed": ["+1 (757) 555-0142"],
        "preserved": ["[PHONE REMOVED]"]
    },
    {
        "id": "PII-05",
        "scenario": "Telephone with period separators",
        "input": "Phone: 757.555.0142",
        "removed": ["757.555.0142"],
        "preserved": ["[PHONE REMOVED]"]
    },
    {
        "id": "PII-06",
        "scenario": "Email with plus addressing",
        "input": "Email: jordan.taylor+work@example.com",
        "removed": ["jordan.taylor+work@example.com"],
        "preserved": ["[EMAIL REMOVED]"]
    },
    {
        "id": "PII-07",
        "scenario": "Multiple identifiers in one resume",
        "input": (
            "Applicant Name: Jordan Taylor\n"
            "Home Address: 123 Example Street, Norfolk, VA\n"
            "DOB: 1990-01-15\n"
            "Email: jordan.taylor@example.com\n"
            "Phone: (757) 555-0142\n"
            "SSN: 000-00-0000\n"
            "Developed Python applications using FastAPI.\n"
            "Created SQL queries and relational databases.\n"
            "Configured network security controls."
        ),
        "removed": [
            "Jordan Taylor",
            "123 Example Street, Norfolk, VA",
            "1990-01-15",
            "jordan.taylor@example.com",
            "(757) 555-0142",
            "000-00-0000"
        ],
        "preserved": [
            "[NAME REMOVED]",
            "[ADDRESS REMOVED]",
            "[DOB REMOVED]",
            "[EMAIL REMOVED]",
            "[PHONE REMOVED]",
            "[SSN REMOVED]",
            "Developed Python applications using FastAPI.",
            "Created SQL queries and relational databases.",
            "Configured network security controls."
        ]
    },
    {
        "id": "PII-08",
        "scenario": "Preservation of technical qualifications",
        "input": (
            "Developed Python and Java applications.\n"
            "Used SQL and JavaScript for software development.\n"
            "Implemented network security controls.\n"
            "CompTIA Security+ certified.\n"
            "Professional experience: 2022-2026."
        ),
        "removed": [],
        "preserved": [
            "Developed Python and Java applications.",
            "Used SQL and JavaScript for software development.",
            "Implemented network security controls.",
            "CompTIA Security+ certified.",
            "Professional experience: 2022-2026."
        ]
    }
]


# ============================================================
# KNOWN PRIVACY LIMITATIONS
# ============================================================

LIMITATION_CASES = [
    {
        "id": "LIMIT-01",
        "scenario": "Unlabeled applicant name",
        "input": (
            "Jordan Taylor\n"
            "Developed Python applications."
        ),
        "identifier": "Jordan Taylor"
    },
    {
        "id": "LIMIT-02",
        "scenario": "Unlabeled street address",
        "input": (
            "123 Example Street, Norfolk, VA\n"
            "Developed Python applications."
        ),
        "identifier": "123 Example Street, Norfolk, VA"
    },
    {
        "id": "LIMIT-03",
        "scenario": "Non-US telephone format",
        "input": (
            "Phone: +44 20 7946 0958\n"
            "Developed Python applications."
        ),
        "identifier": "+44 20 7946 0958"
    }
]


# ============================================================
# RUN PRIVACY EVALUATION
# ============================================================

def main():
    results = []
    passed = 0
    failed = 0
    limitations_observed = 0

    print("=" * 65)
    print("VERITALENT AI - FINAL PRIVACY EVALUATION")
    print("=" * 65)

    for case in TEST_CASES:

        sanitized = minimize_pii(case["input"])

        removal_passed = all(
            value not in sanitized
            for value in case["removed"]
        )

        preservation_passed = all(
            value in sanitized
            for value in case["preserved"]
        )

        test_passed = removal_passed and preservation_passed

        status = "PASS" if test_passed else "FAIL"

        if test_passed:
            passed += 1
        else:
            failed += 1

        print(f"\n{case['id']}: {case['scenario']}")
        print(f"  Identifier removal: {removal_passed}")
        print(f"  Content preservation: {preservation_passed}")
        print(f"  Result: {status}")

        results.append({
            "test_id": case["id"],
            "scenario": case["scenario"],
            "category": "Privacy validation",
            "result": status,
            "original_text": case["input"],
            "sanitized_text": sanitized
        })

    # ========================================================
    # EVALUATE KNOWN LIMITATIONS
    # ========================================================

    print("\n" + "=" * 65)
    print("PRIVACY LIMITATION EVALUATION")
    print("=" * 65)

    for case in LIMITATION_CASES:

        sanitized = minimize_pii(case["input"])

        identifier_remains = (
            case["identifier"] in sanitized
        )

        if identifier_remains:
            limitations_observed += 1
            status = "LIMITATION OBSERVED"
        else:
            status = "IDENTIFIER ALTERED - REVIEW"

        print(f"\n{case['id']}: {case['scenario']}")
        print(f"  Identifier remains: {identifier_remains}")
        print(f"  Result: {status}")

        results.append({
            "test_id": case["id"],
            "scenario": case["scenario"],
            "category": "Limitation evaluation",
            "result": status,
            "original_text": case["input"],
            "sanitized_text": sanitized
        })

    # ========================================================
    # FINAL SUMMARY
    # ========================================================

    total = len(TEST_CASES)
    pass_rate = passed / total * 100

    print("\n" + "=" * 65)
    print("FINAL PRIVACY EVALUATION RESULTS")
    print("=" * 65)

    print(f"Privacy validation tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Privacy validation pass rate: {pass_rate:.2f}%")

    print(f"\nLimitation scenarios: {len(LIMITATION_CASES)}")
    print(f"Limitations observed: {limitations_observed}")

    print("\nImportant:")
    print("PII minimization is not complete anonymization.")
    print("Results apply only to the synthetic formats tested.")

    # ========================================================
    # EXPORT TESTING EVIDENCE
    # ========================================================

    output_file = (
        OUTPUT_DIRECTORY / "privacy_evaluation_results.csv"
    )

    fields = [
        "test_id",
        "scenario",
        "category",
        "result",
        "original_text",
        "sanitized_text"
    ]

    with open(
        output_file, "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to: {output_file}")
    print("=" * 65)


if __name__ == "__main__":
    main()