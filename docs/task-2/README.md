

\# Task 02 – Build CI Tests



\## 1. Project Overview



This project implements automated Continuous Integration (CI) checks

for a simulated delivery pipeline.



The objective is to validate Python code quality and automatically

test CSV validation logic whenever code is pushed or a pull request

is created.



The project uses synthetic practice data and does not interact with

real client systems or production environments.



\## 2. Tools and Technologies



\- Python 3.11

\- pytest – automated testing

\- Ruff – Python linting

\- Git and GitHub

\- GitHub Actions – CI automation



\## 3. CI Workflow



The CI pipeline consists of the following stages:



1\. Developer pushes code or creates a pull request.

2\. GitHub Actions checks out the repository.

3\. Python 3.11 environment is configured.

4\. Development dependencies are installed.

5\. Ruff performs code quality checks.

6\. pytest executes automated validation tests.

7\. The workflow succeeds only if both gates pass.



\## 4. Test Cases



| Test ID | Scenario | Expected Result | Observed Result |

|---|---|---|---|

| TC01 | Original practice CSV | Accepted | PASS |

| TC02 | Empty input | Rejected | PASS |

| TC03 | Negative duration | Rejected | PASS |

| TC04 | Duplicate run ID | Rejected | PASS |

| TC05 | Missing required column | Rejected | PASS |



All five automated test cases passed locally.



\## 5. Assumptions and Decisions



\- The supplied practice-data.csv is the primary valid input.

\- Existing Task 1 CSV validation logic is reused.

\- Additional invalid test inputs are generated synthetically

&#x20; using pytest temporary directories.

\- The required fields are run\_id, stage, status,

&#x20; duration\_seconds, and version.

\- Negative durations are invalid.

\- Duplicate run IDs are invalid.

\- Empty files and missing required columns are rejected.

\- Python 3.11 is used consistently for local and CI execution.

\- Ruff is selected as the linting tool.

\- pytest is selected as the automated testing framework.

\- CI is triggered on pushes and pull requests.



\## 6. Setup and Reproduction



Install Python 3.11.



Install development dependencies:



&#x20;   python -m pip install -r requirements-dev.txt



Run lint checks:



&#x20;   python -m ruff check scripts tests



Run automated tests:



&#x20;   python -m pytest tests/ -v



\## 7. Evidence



Evidence is stored in the evidence/task-2/ directory.



Planned evidence:



\- lint-results.png – successful Ruff validation.

\- pytest-results.png – five passing automated tests.

\- github-actions-success.png – successful GitHub Actions run.



\## 8. Limitations



\- The project simulates a delivery pipeline and does not deploy

&#x20; an actual application.

\- The tests cover the implemented CSV validation rules.

\- Stage, status, and version values are not restricted to

&#x20; predefined enumerations.

\- CI execution depends on GitHub-hosted runners.

\- Local test success does not independently prove remote CI success.

\- No production credentials, accounts, or systems are used.



\## 9. Conclusion



The project implements automated lint and test gates for a

simulated delivery pipeline.



All five automated tests passed locally, and Ruff reported

no linting errors.



The GitHub Actions workflow is configured to automate both

checks on pushes and pull requests.



