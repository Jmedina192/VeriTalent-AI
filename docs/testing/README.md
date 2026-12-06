# Final Release Testing and Verification

**Project:** VeriTalent AI  
**Course:** CMSC 495 – Computer Science Capstone  
**Team:** Group 4  
**Prepared by:** Karen Miller – Integration Lead  
**Testing Date:** December 3, 2026  
**Documentation Updated:** December 6, 2026

## Automated Testing and Code Coverage

| Metric | Initial Testing | Final Testing |
|---|---:|---:|
| Automated tests passed | 33/33 | 47/47 |
| Backend code coverage | 85% | 98% |

Backend code coverage increased by 13 percentage points.

### Final Backend Coverage

| Module | Coverage |
|---|---:|
| main.py | 95% |
| gemini_service.py | 100% |
| pdf_service.py | 100% |
| pii_service.py | 100% |
| Overall backend coverage | 98% |

### Supporting Screenshots

- [Initial Automated Testing Results – 33 Tests Passed](01_Baseline_Test_Results.png)
- [Initial Backend Code Coverage – 85%](02_Baseline_Code_Coverage.png)
- [Final Regression Testing – Part 1](18_Final_Regression_Testing_1.png)
- [Final Regression Testing – Part 2](18_Final_Regression_Testing_2.png)
- [Final Backend Code Coverage – 98%](19_Final_Code_Coverage.png)

## AI Performance and Reliability

| Metric | Result |
|---|---:|
| Initial benchmark success | 9/10 |
| Repeat benchmark success | 10/10 |
| Minimum response time | 1.09 seconds |
| Median response time | 3.56 seconds |
| Mean response time | 5.12 seconds |
| Maximum response time | 14.82 seconds |
| 95th percentile response time | 12.14 seconds |
| Performance target | 15 seconds |
| Correct skill classifications | 50/50 |
| Evidence-validation checks passed | 50/50 |
| Human review safeguards | 10/10 |
| Uncertainty flags | 50/50 |

All ten repeat benchmark evaluations met the 15-second
performance target. These results apply to the synthetic
evaluation scenarios tested.

### Supporting Screenshots

- [AI Response-Time Benchmark](14_Performance_Response_Time_Evaluation.png)
- [Final AI Reliability and Classification Results](Corrected%20AI%20Run%2010%20and%20evaluation.png)

## Limited Scalability Evaluation

- 36 of 36 local API requests succeeded.
- Concurrency levels of 1, 5, 10, and 20 were tested.
- Testing evaluated the local OpenAPI endpoint.
- Concurrent Gemini processing was not tested.
- Production scalability has not been established.

### Supporting Screenshots

- [Concurrent API Testing – Part 1](15_Limited_Scalability_Evaluation_1.png)
- [Concurrent API Testing – Part 2 and Final Results](15_Limited_Scalability_Evaluation_2.png)

## Security and Vulnerability Remediation

- Initial Python dependency audit: 30 entries representing
  15 unique known vulnerabilities.
- Post-remediation audit: no known vulnerabilities detected.
- Dependency compatibility: no broken requirements detected.
- All 47 regression tests passed following remediation.
- Git exclusion rules were verified for sensitive local
  configuration files and generated development files.
- Live AI integration was successfully validated following
  dependency remediation.

### Supporting Screenshots

- [Initial Python Dependency Vulnerability Audit](13_Python_Vulnerability_Baseline.png)
- [Python Dependency Audit After Remediation](13_Python_Vulnerability_Remediation.png)
- [Git Exclusion and Credential File Protection Verification](12_Security_Git_Exclusion_Verification.png)
- [Post-Remediation Live Application Validation](13_Python_Post_Remediation_Live_Validation.png)

## Privacy and Responsible AI Evaluation

- All eight additional privacy validation tests passed.
- Three personal information recognition limitations were
  documented.
- The application resisted the tested prompt injection attempt.
- Limited fairness testing produced consistent classifications
  for synthetic applicants with identical qualifications.
- Human review remains required when interpreting AI findings.
- The application does not automatically rank or reject applicants
  or make hiring decisions.

### Supporting Screenshots

- [Privacy Validation Results and Documented Limitations](12_Security_Privacy_Evaluation_2.png)
- [Prompt Injection Resistance Testing](10_AI_Prompt_Injection_Test.png.png)
- [Fairness Testing – Synthetic Applicant 1](08_AI_Fairness_Test_Applicant_1.png.png)
- [Fairness Testing – Synthetic Applicant 2](09_AI_Fairness_Test_Applicant_2.png.png)

## Frontend Verification

Frontend verification included TypeScript type checking
and successful production build compilation.

These checks demonstrate frontend build readiness but do
not establish production deployment.

### Supporting Screenshots

- [Frontend Type Checking Results](16_Frontend_Typecheck.png)
- [Successful Frontend Production Build](16_Frontend_Production_Build.png)

## Continuous Integration

Final integration improvements were submitted through pull
requests #6, #7, and #8. Frontend security improvements were
submitted through pull request #9.

All four pull requests were successfully merged into the main
branch and passed subsequent GitHub Actions checks.

### Supporting Screenshot

- [Successful GitHub Actions Workflow Verification](22_Continuous_Integration_Verification.png)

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

External Gemini service availability remains a dependency
that can affect application reliability.

Dependency audit results reflect the security status of
the evaluated environment at the time of testing.

## Summary

Final release verification demonstrates measurable improvements
in automated testing, backend code coverage, dependency security,
AI reliability, and integration quality.

The supporting screenshots, evaluation scripts, CSV results,
pull requests, and documented limitations provide evidence of
the team's iterative development, software quality assurance,
and responsible AI engineering practices.
