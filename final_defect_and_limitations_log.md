# VeriTalent AI - Final Defect and Limitations Log

**Course:** CMSC 495 - Computer Science Capstone
**Unit:** Unit 8 - Final Release
**Author:** Karen Miller
**Role:** Integration Lead
**Date:** December 3, 2026

## 1. Purpose

This document records defects, security findings, system
limitations, corrective actions, and verification results
identified during final release testing of VeriTalent AI.

All evaluations involving applicant information used
synthetic data. Changes made locally require repository
review and approval before integration into the main branch.

## 2. Defect and Corrective Action Log

### DEF-01 - Python Dependency Vulnerabilities

**Finding:**
The initial pip-audit scan reported 30 vulnerability
findings representing 15 unique vulnerability identifiers
across four Python packages.

**Corrective Action:**
- Upgraded pip from 24.3.1 to 26.3.
- Upgraded pytest from 8.3.3 to 9.0.3.
- Upgraded python-dotenv from 1.0.1 to 1.2.2.
- Upgraded FastAPI from 0.115.0 to 0.165.1.
- Upgraded Starlette from 0.38.6 to 1.10.0.
- Retained Pydantic version 2.9.2.
- Updated backend/requirements.txt with verified versions.
- Explicitly pinned the patched Starlette dependency.

**Verification:**
- Dependency compatibility check: no broken requirements.
- Repeat vulnerability scan: no known vulnerabilities found.
- Automated regression testing: 47 of 47 tests passed.
- Backend startup and API documentation: passed.
- Live Gemini integration: passed on retry.

**Status:** Resolved locally; pending repository review.

### DEF-02 - Incomplete Git Exclusion Configuration

**Finding:**
The existing .gitignore configuration did not explicitly
exclude several frontend-generated files and additional
local environment files.

**Corrective Action:**
Added exclusion rules for:

- node_modules/
- .next/
- *.tsbuildinfo
- .env.local
- .env.*.local
- htmlcov_expanded/

**Verification:**
- Seven Git exclusion checks passed.
- Four Git non-exclusion checks passed.
- Existing .env exclusion was verified.
- Testing scripts and selected CSV evidence remained
  eligible for Git tracking.

**Status:** Resolved locally; pending repository review.

**Limitation:**
Local exclusion testing does not establish whether
credentials have previously appeared in remote Git history.

### DEF-03 - Intermittent AI Service Unavailability

**Finding:**
Intermittent HTTP 503 responses occurred during live
AI integration testing.

**Corrective Action and Investigation:**
- Restarted the backend without automatic reload.
- Verified successful backend startup.
- Confirmed Gemini API key loading without exposing
  credentials.
- Verified direct Gemini API connectivity.
- Repeated the affected application evaluation.

**Verification:**
- Initial ten-scenario evaluation: 9 successful requests.
- Subsequent ten-scenario evaluation: 10 successful requests.
- Post-dependency-upgrade live evaluation passed on retry.
- Direct Gemini connectivity test returned successfully.

**Status:** Successful retesting; root cause unconfirmed.

**Recommendation:**
Investigate controlled retry mechanisms, service
availability monitoring, and improved diagnostic logging.

Network instability and temporary external service
unavailability remain possible causes but were not
independently confirmed.

### DEF-04 - Frontend Dependency Vulnerabilities

**Finding:**
The npm audit reported two vulnerabilities:

- One moderate vulnerability.
- One high vulnerability.

The findings involve PostCSS and its dependency
relationship with Next.js.

**Corrective Action:**
No frontend dependency changes were made by the
Integration Lead.

The audit recommended upgrading Next.js to version
16.5.0 and identified the upgrade as a breaking change.

**Recommendation:**
Refer the findings to the Interface Designer for
compatibility assessment, remediation, and retesting.

**Verification:**
- TypeScript validation passed.
- Existing frontend production build passed.
- Production compilation completed in 2.9 seconds.
- Static page generation completed successfully.

Successful compilation does not resolve the identified
security vulnerabilities.

**Status:** Outstanding; frontend owner review required.

### DEF-05 - Unexpected Missing-PDF Error Message

**Finding:**
An unexpected AI evaluation error message was displayed
during an initial missing-PDF validation attempt.

**Corrective Action:**
Refreshed the application and repeated the validation test.

**Verification:**
The application subsequently displayed the expected
message requiring a nonempty PDF file no larger than
5 MB.

**Status:** Not reproduced during retesting.

**Recommendation:**
Monitor the behavior during future interface testing.

## 3. Known System Limitations

### LIM-01 - Unlabeled Applicant Names

The PII minimization service removes recognized labeled
names but does not reliably remove unlabeled names.

**Recommendation:** Expand personal name recognition.

### LIM-02 - Unlabeled Street Addresses

Unlabeled street addresses remained in the sanitized
text during privacy evaluation.

**Recommendation:** Extend address detection beyond
labeled fields.

### LIM-03 - International Telephone Numbers

The current telephone recognition rules primarily
support common United States telephone formats.

A non-US telephone number remained during testing.

**Recommendation:** Expand international telephone
number recognition.

### LIM-04 - Variable AI Response Times

Sequential AI evaluation produced the following results:

- Successful requests: 10 of 10.
- Mean response time: 5.1199 seconds.
- Median response time: 3.5578 seconds.
- Minimum response time: 1.0926 seconds.
- Maximum response time: 14.8170 seconds.
- 95th-percentile response time: 12.1440 seconds.
- Sample standard deviation: 4.1195 seconds.

These measurements were collected before dependency
remediation and establish a limited performance baseline.

**Recommendation:** Expand performance testing and
monitor external AI service response times.

### LIM-05 - Limited Scalability Verification

Local backend concurrency testing evaluated 1, 5, 10,
and 20 simultaneous requests to the OpenAPI endpoint.

All 36 measured requests succeeded.

This evaluation does not establish concurrent Gemini
processing capacity, sustained throughput, or production
scalability.

**Recommendation:** Conduct controlled AI workload
and sustained-load testing before production deployment.

### LIM-06 - Dependency Deprecation Warning

One testing-client deprecation warning remained during
post-remediation regression testing.

All 47 automated tests passed.

**Recommendation:** Review testing-client compatibility
during future dependency maintenance.

### LIM-07 - Limited AI Evaluation Dataset

The successful ten-scenario synthetic evaluation
produced 50 correct skill classifications out of 50.

These results apply only to the evaluated scenarios
and do not establish general model accuracy or fairness.

**Recommendation:** Expand the evaluation dataset to
include additional terminology, resume formats,
professional backgrounds, and adversarial inputs.

### LIM-08 - Incomplete Anonymization

Additional privacy testing produced:

- Eight of eight privacy validation tests passed.
- Three anticipated privacy limitations confirmed.

PII minimization reduces exposure of recognized
personal identifiers but does not guarantee complete
anonymization.

**Recommendation:** Strengthen privacy controls before
processing real applicant information.

## 4. Change Control and Review Requirements

The following locally verified changes require review
before incorporation into the shared repository:

1. Git exclusion configuration improvements.
2. Python dependency security upgrades.
3. Additional automated validation tests.
4. Final AI evaluation script and supporting results.
5. Additional privacy evaluation script and results.
6. Limited scalability evaluation script and results.
7. Defect and limitations documentation.

The Lead Architect should review the proposed repository
changes and their integration implications.

The Interface Designer should review the outstanding
frontend dependency vulnerabilities.

Changes should be submitted through GitHub pull requests
with documented justification and verification evidence.

No approval or merge is claimed at the time of writing.

## 5. Conclusion

Final release testing identified actionable security
findings, intermittent service availability issues,
and limitations requiring future development.

Local Python dependency remediation eliminated all
previously reported vulnerability findings in the
subsequent scan while preserving automated test
functionality and successful live integration.

Additional privacy, performance, reliability, and
scalability evaluations provided measurable evidence
of system behavior within the tested conditions.

The results support the feasibility of VeriTalent AI
as a locally functioning capstone prototype. They do
not establish production readiness, complete privacy
protection, or the absence of undiscovered vulnerabilities.

Outstanding findings and proposed changes require
appropriate team review and documented resolution.