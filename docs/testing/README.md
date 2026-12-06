# Final Release Testing and Verification

**Project:** VeriTalent AI  
**Course:** CMSC 495 – Computer Science Capstone  
**Team:** Group 4  
**Prepared by:** Karen Miller – Integration Lead  
**Testing Date:** December 3, 2026

## Automated Testing and Code Coverage

| Metric | Initial Testing | Final Testing |
|---|---:|---:|
| Automated tests passed | 33/33 | 47/47 |
| Backend code coverage | 85% | 98% |

Backend code coverage increased by 13 percentage points.

## Final Backend Coverage

| Module | Coverage |
|---|---:|
| main.py | 95% |
| gemini_service.py | 100% |
| pdf_service.py | 100% |
| pii_service.py | 100% |
| Overall backend coverage | 98% |

## AI Performance and Reliability

| Metric | Result |
|---|---:|
| Initial benchmark success | 9/10 |
| Repeat benchmark success | 10/10 |
| Minimum response time | 1.09 seconds |
| Median response time | 3.56 seconds |
| Mean response time | 5.12 seconds |
| Maximum response time | 14.82 seconds |
| Performance target | 15 seconds |
| Correct skill classifications | 50/50 |
| Evidence-validation checks passed | 50/50 |
| Human review safeguards | 10/10 |
| Uncertainty flags | 50/50 |

All ten repeat benchmark evaluations met the 15-second
performance target.

## Limited Scalability Evaluation

- 36 of 36 local API requests succeeded.
- Concurrency levels of 1, 5, 10, and 20 were tested.
- Concurrent Gemini processing was not tested.
- Production scalability has not been established.

## Security and Privacy Evaluation

- Initial Python dependency audit: 30 entries representing
  15 unique known vulnerabilities.
- Post-remediation audit: no known vulnerabilities detected.
- Dependency compatibility: no broken requirements detected.
- All 47 regression tests passed following remediation.
- All eight additional privacy validation tests passed.
- Three personal information recognition limitations were documented.
- The application resisted the tested prompt injection attempt.
- Limited fairness testing produced consistent classifications
  for synthetic applicants with identical qualifications.

## Continuous Integration

Final integration improvements were submitted through pull
requests #6, #7, and #8. Frontend security improvements were
submitted through pull request #9.

All four pull requests were successfully merged into the main
branch and passed subsequent GitHub Actions checks.

### Pull Requests

- [PR #6 – Updated Git Exclusion Rules](https://github.com/Jmedina192/VeriTalent-AI/pull/6)
- [PR #7 – Updated Python Dependencies](https://github.com/Jmedina192/VeriTalent-AI/pull/7)
- [PR #8 – Final Release Testing and Documentation](https://github.com/Jmedina192/VeriTalent-AI/pull/8)
- [PR #9 – Frontend Security Vulnerability Remediation](https://github.com/Jmedina192/VeriTalent-AI/pull/9)

[GitHub Actions Workflow History](https://github.com/Jmedina192/VeriTalent-AI/actions)

## Supporting Testing Materials

### Evaluation Results

- [AI Evaluation Results](https://github.com/Jmedina192/VeriTalent-AI/blob/main/ai_evaluation_results_run1.csv)
- [AI Request Results](https://github.com/Jmedina192/VeriTalent-AI/blob/main/ai_request_results_run1.csv)
- [Privacy Evaluation Results](https://github.com/Jmedina192/VeriTalent-AI/blob/main/privacy_evaluation_results.csv)
- [Scalability Evaluation Results](https://github.com/Jmedina192/VeriTalent-AI/blob/main/scalability_evaluation_results.csv)

### Evaluation Scripts

- [AI Evaluation Script](https://github.com/Jmedina192/VeriTalent-AI/blob/main/final_ai_evaluation.py)
- [Privacy Evaluation Script](https://github.com/Jmedina192/VeriTalent-AI/blob/main/final_privacy_evaluation.py)
- [Scalability Evaluation Script](https://github.com/Jmedina192/VeriTalent-AI/blob/main/final_scalability_evaluation.py)

### Defects and Limitations

- [Final Defect and Limitations Log](https://github.com/Jmedina192/VeriTalent-AI/blob/main/final_defect_and_limitations_log.md)

## Testing Limitations

These results demonstrate the functionality and quality of
the evaluated prototype under controlled testing conditions.

They do not establish production readiness, comprehensive
AI fairness, complete anonymization, production scalability,
or automated deployment.

All applicant evaluation testing used synthetic data.
