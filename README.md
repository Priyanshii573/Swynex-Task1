\# Swynex Internship Task 01 – Repository Workflow



\## 1. Project Overview



This project demonstrates a structured Git repository workflow, CSV input validation, and a protected release process using a local Git environment.



The assignment uses synthetic practice data and does not interact with production systems.



\## 2. Project Structure



```text

Swynex-assignment-1/

├── data/

│   ├── original/

│   └── working/

├── docs/

│   ├── initial-work.md

│   └── workflow.md

├── evidence/

│   └── T01.png
    └── release-protection.png

├── scripts/

│   └── validate\_csv.py

└── README.md

```



\## 3. Git Branching Strategy



The project follows this branch workflow:



\- `main`: Protected release branch.

\- `develop`: Integration branch.

\- `feature/initial-workflow`: Initial implementation branch.

\- `release/v1.0`: Release verification branch.



Workflow:



`feature/initial-workflow` → `develop` → `release/v1.0` → `main`



Changes are validated before being merged into the protected release branch.



\## 4. CSV Validation



The Python validation script checks:



\- Required columns are present.

\- Input file is not empty.

\- Required fields contain values.

\- `run\_id` values are unique.

\- `duration\_seconds` contains a non-negative integer.

\- Input can use comma-separated or tab-separated fields.



\### Run the validation script



```powershell

python scripts/validate\_csv.py data/working/practice-data.csv

```



\### Validation test cases



| Test ID | Test case | Expected result | Observed result |

|---|---|---|---|

| T01 | Normal input | 24 records accepted | PASS: 24 records validated |

| T02 | Empty input | Input rejected | FAIL: Empty input file |

| T03 | Negative duration | Input rejected | FAIL: Negative duration at row 2 |



All three test cases behaved as expected.



\## 5. Release Protection



A local bare Git repository is configured as the protected remote.



A `pre-receive` hook enforces the following rules for `main`:



\- Rejects non-fast-forward updates.

\- Requires a merge commit.

\- Requires an approved release branch to be included in the merge history.



An unauthorized update was tested and rejected. The approved release merge was accepted.



This demonstrates release protection locally; it is not GitHub branch protection.



## 6. Evidence

- `evidence/T01.png`: Combined terminal evidence for validation tests T01, T02, and T03.
- `evidence/release-protection.png`: Evidence showing an unauthorized update rejected by the pre-receive hook.



\## 7. Inputs and Assumptions



\- All practice records are synthetic.

\- The original input files are preserved in `data/original/`.

\- Working copies and validation test files are stored in `data/working/`.

\- Negative duration values are treated as invalid.

\- No real credentials, personal data, or production resources are used.



\## 8. Limitations



\- The repository workflow and protection hook run locally.

\- No external Git hosting or production deployment is configured.

\- Stage, status, and version values are not restricted to predefined enumerations because the supplied data dictionary does not specify allowed values.



\## 9. Tools Used



\- Git

\- Python

\- PowerShell

\- Visual Studio Code / Notepad

\- Local bare Git repository and Git hooks

