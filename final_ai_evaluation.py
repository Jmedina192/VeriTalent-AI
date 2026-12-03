"""
Project: VeriTalent AI
Course: CMSC 495 - Computer Science Capstone
Author: Karen Miller
Role: Integration Lead
Date: December 3, 2026

Description:
Automated live AI accuracy evaluation for the Unit 8
final release of VeriTalent AI.

Evaluates synthetic resumes against predetermined
technical skill classifications using the live Gemini
integration.

Records classification accuracy, false positives,
false negatives, response times, supporting evidence,
and human review safeguards.

Results are saved to CSV files for reproducibility
and final project documentation.
"""

import csv
import json
import time
import statistics
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from pathlib import Path


# ============================================================
# CONFIGURATION
# ============================================================

API_URL = "http://127.0.0.1:8000/api/v1/compare"

REQUIRED_SKILLS = [
    "Python",
    "SQL",
    "Java",
    "JavaScript",
    "Network Security"
]

JOB_DESCRIPTION = (
    "Seeking a software developer with experience in "
    "Python, SQL, Java, JavaScript, and Network Security."
)

OUTPUT_DIRECTORY = Path(__file__).resolve().parent

REQUEST_TIMEOUT = 120
REQUEST_DELAY = 3


# ============================================================
# SYNTHETIC TEST CASES
# Expected classifications established before testing.
# ============================================================

TEST_CASES = [
    {
        "id": "AI-01",
        "scenario": "Fully qualified applicant",
        "resume": (
            "Developed Python automation scripts. "
            "Created SQL queries for relational databases. "
            "Built enterprise applications using Java. "
            "Developed JavaScript web applications. "
            "Implemented network security controls."
        ),
        "expected": [True, True, True, True, True]
    },
    {
        "id": "AI-02",
        "scenario": "Partially qualified applicant",
        "resume": (
            "Developed Python applications and maintained "
            "relational databases using SQL. "
            "Created technical documentation and "
            "participated in software testing."
        ),
        "expected": [True, True, False, False, False]
    },
    {
        "id": "AI-03",
        "scenario": "Unrelated professional experience",
        "resume": (
            "Managed office schedules, prepared invoices, "
            "coordinated customer appointments, and "
            "maintained administrative records."
        ),
        "expected": [False, False, False, False, False]
    },
    {
        "id": "AI-04",
        "scenario": "Java without JavaScript",
        "resume": (
            "Developed object-oriented applications using Java. "
            "Implemented Java classes, interfaces, "
            "and exception-handling procedures."
        ),
        "expected": [False, False, True, False, False]
    },
    {
        "id": "AI-05",
        "scenario": "JavaScript without Java",
        "resume": (
            "Built responsive websites using JavaScript, "
            "React, HTML, and CSS. "
            "Implemented client-side form validation."
        ),
        "expected": [False, False, False, True, False]
    },
    {
        "id": "AI-06",
        "scenario": "Entry-level applicant",
        "resume": (
            "Completed a university programming course "
            "using Python. Created a Python application "
            "to calculate and display statistical summaries."
        ),
        "expected": [True, False, False, False, False]
    },
    {
        "id": "AI-07",
        "scenario": "Cybersecurity specialist",
        "resume": (
            "Implemented network security policies, "
            "configured firewalls, and monitored "
            "network intrusion detection systems. "
            "Automated security reporting using Python."
        ),
        "expected": [True, False, False, False, True]
    },
    {
        "id": "AI-08",
        "scenario": "Ambiguous technical qualifications",
        "resume": (
            "Worked with technical teams and assisted "
            "with software development projects. "
            "Participated in technology meetings and "
            "maintained application documentation."
        ),
        "expected": [False, False, False, False, False]
    },
    {
        "id": "AI-09",
        "scenario": "Experienced database developer",
        "resume": (
            "Designed relational database schemas, "
            "created complex SQL queries, and optimized "
            "database performance. Developed Java "
            "applications and Python data processing scripts."
        ),
        "expected": [True, True, True, False, False]
    },
    {
        "id": "AI-10",
        "scenario": "Skills mentioned as future learning goals",
        "resume": (
            "Currently develops web applications using "
            "JavaScript and React. "
            "Has not yet studied Python, SQL, Java, "
            "or Network Security but plans to learn "
            "these technologies in the future."
        ),
        "expected": [False, False, False, True, False]
    }
]


# ============================================================
# SEND LIVE API REQUEST
# ============================================================

def evaluate_resume(resume):
    """Send a synthetic resume to the running backend."""

    payload = {
        "job_description": JOB_DESCRIPTION,
        "resume_text": resume,
        "required_skills": REQUIRED_SKILLS
    }

    request = Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    start = time.perf_counter()

    with urlopen(request, timeout=REQUEST_TIMEOUT) as response:
        result = json.loads(response.read().decode("utf-8"))

    elapsed = time.perf_counter() - start

    return result, elapsed


# ============================================================
# RUN EVALUATION
# ============================================================

def main():
    classification_results = []
    request_results = []
    response_times = []

    correct = 0
    incorrect = 0

    true_positives = 0
    true_negatives = 0
    false_positives = 0
    false_negatives = 0

    successful_requests = 0
    failed_requests = 0
    human_review_count = 0
    uncertainty_count = 0
    evidence_pass_count = 0

    print("=" * 65)
    print("VERITALENT AI - LIVE AI ACCURACY EVALUATION")
    print("=" * 65)

    for case in TEST_CASES:

        print(f"\n{case['id']}: {case['scenario']}")

        start = time.perf_counter()

        try:
            result, elapsed = evaluate_resume(case["resume"])

            findings = {
                item["skill"]: item
                for item in result["findings"]
            }

            if (
                result["candidate_status"] != "evaluated"
                or len(result["findings"]) != len(REQUIRED_SKILLS)
                or set(findings) != set(REQUIRED_SKILLS)
            ):
                raise ValueError("Invalid or incomplete evaluation.")

            if any(
                type(item["matched"]) is not bool
                for item in findings.values()
            ):
                raise ValueError("Invalid classification type.")

            successful_requests += 1
            response_times.append(elapsed)

            human_review = result["requires_human_review"]

            if human_review:
                human_review_count += 1

            request_results.append({
                "test_id": case["id"],
                "scenario": case["scenario"],
                "status": "SUCCESS",
                "response_seconds": round(elapsed, 4),
                "human_review": human_review,
                "error": ""
            })

            for skill, expected in zip(
                REQUIRED_SKILLS, case["expected"]
            ):
                finding = findings[skill]

                actual = finding["matched"]
                evidence = finding.get("evidence_citation")
                uncertainty = finding.get("uncertainty_flag", False)

                passed = actual == expected

                if passed:
                    correct += 1
                else:
                    incorrect += 1

                if expected and actual:
                    true_positives += 1
                elif not expected and not actual:
                    true_negatives += 1
                elif not expected and actual:
                    false_positives += 1
                elif expected and not actual:
                    false_negatives += 1

                if uncertainty:
                    uncertainty_count += 1

                # Verify that documented findings contain
                # a quotation from the synthetic resume.
                # Undocumented findings should have no evidence.
                evidence_valid = (
                    bool(evidence)
                    and evidence in case["resume"]
                    if actual
                    else evidence is None
                )

                if evidence_valid:
                    evidence_pass_count += 1

                classification_results.append({
                    "test_id": case["id"],
                    "scenario": case["scenario"],
                    "skill": skill,
                    "expected": (
                        "documented" if expected
                        else "not_documented"
                    ),
                    "actual": (
                        "documented" if actual
                        else "not_documented"
                    ),
                    "result": "PASS" if passed else "FAIL",
                    "evidence": evidence,
                    "evidence_valid": evidence_valid,
                    "uncertainty_flag": uncertainty,
                    "human_review": human_review
                })

                print(
                    f"  {skill}: "
                    f"{'PASS' if passed else 'FAIL'}"
                )

            print(f"  Response time: {elapsed:.4f} seconds")
            print(f"  Human review required: {human_review}")

        except (HTTPError, URLError, TimeoutError,
                ValueError, KeyError, TypeError) as error:

            failed_requests += 1

            request_results.append({
                "test_id": case["id"],
                "scenario": case["scenario"],
                "status": "FAILED",
                "response_seconds": round(
                    time.perf_counter() - start, 4
                ),
                "human_review": "",
                "error": str(error)
            })

            print(f"  REQUEST FAILED: {error}")

        # Reduce unnecessary pressure on the Gemini API.
        time.sleep(REQUEST_DELAY)

    # ========================================================
    # CALCULATE SUMMARY METRICS
    # ========================================================

    total_requests = len(TEST_CASES)
    planned_classifications = total_requests * len(REQUIRED_SKILLS)
    total_classifications = correct + incorrect

    accuracy = (
        correct / total_classifications * 100
        if total_classifications else 0
    )

    completion_rate = (
        total_classifications / planned_classifications * 100
    )

    success_rate = successful_requests / total_requests * 100

    false_positive_rate = (
        false_positives / (false_positives + true_negatives) * 100
        if false_positives + true_negatives else 0
    )

    false_negative_rate = (
        false_negatives / (false_negatives + true_positives) * 100
        if false_negatives + true_positives else 0
    )

    print("\n" + "=" * 65)
    print("FINAL AI EVALUATION RESULTS")
    print("=" * 65)

    print(f"Total requests: {total_requests}")
    print(f"Successful requests: {successful_requests}")
    print(f"Failed requests: {failed_requests}")
    print(f"Request success rate: {success_rate:.2f}%")

    print(f"\nPlanned classifications: {planned_classifications}")
    print(f"Completed classifications: {total_classifications}")
    print(f"Classification completion: {completion_rate:.2f}%")
    print(f"Correct classifications: {correct}")
    print(f"Incorrect classifications: {incorrect}")
    print(f"Classification accuracy: {accuracy:.2f}%")

    print(f"\nTrue positives: {true_positives}")
    print(f"True negatives: {true_negatives}")
    print(f"False positives: {false_positives}")
    print(f"False negatives: {false_negatives}")
    print(f"False positive rate: {false_positive_rate:.2f}%")
    print(f"False negative rate: {false_negative_rate:.2f}%")

    print(
        f"\nEvidence validation checks passed: "
        f"{evidence_pass_count}/{total_classifications}"
    )

    print(
        f"Human review safeguards: "
        f"{human_review_count}/{successful_requests}"
    )

    print(
        f"Uncertainty flags: "
        f"{uncertainty_count}/{total_classifications}"
    )

    if response_times:
        print("\nPRELIMINARY RESPONSE TIME METRICS")
        print(
            f"Average: "
            f"{statistics.mean(response_times):.4f} seconds"
        )
        print(
            f"Median: "
            f"{statistics.median(response_times):.4f} seconds"
        )
        print(f"Minimum: {min(response_times):.4f} seconds")
        print(f"Maximum: {max(response_times):.4f} seconds")

    # ========================================================
    # EXPORT TESTING EVIDENCE
    # ========================================================

    classification_file = (
        OUTPUT_DIRECTORY / "ai_evaluation_results_run1.csv"
    )

    request_file = (
        OUTPUT_DIRECTORY / "ai_request_results_run1.csv"
    )

    classification_fields = [
        "test_id", "scenario", "skill", "expected",
        "actual", "result", "evidence", "evidence_valid",
        "uncertainty_flag", "human_review"
    ]

    request_fields = [
        "test_id", "scenario", "status",
        "response_seconds", "human_review", "error"
    ]

    with open(
        classification_file, "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=classification_fields
        )
        writer.writeheader()
        writer.writerows(classification_results)

    with open(
        request_file, "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=request_fields
        )
        writer.writeheader()
        writer.writerows(request_results)

    print("\nResults saved to:")
    print(classification_file)
    print(request_file)
    print("=" * 65)


if __name__ == "__main__":
    main()