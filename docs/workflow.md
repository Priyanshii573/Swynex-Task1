# Repository Workflow - Swynex Task 01

## 1. Workflow Overview

The project follows a feature-based Git workflow with a protected release path.

## 2. Branch Structure

- main: Protected release branch containing approved changes.
- develop: Integration branch for tested development work.
- feature/initial-workflow: Branch for implementing project changes.
- release/v1.0: Branch for final verification before release.

## 3. Workflow Diagram

```text
feature/initial-workflow
          |
          | Code changes and validation
          v
       develop
          |
          | Review and testing
          v
     release/v1.0
          |
          | Final verification
          v
        main
   (Protected branch)
```

## 4. Validation Process

1. Normal input: Verify that all 24 records are valid.
2. Empty input: Reject an empty input file.
3. Constraint violation: Reject negative duration values.

## 5. Release Protection

Changes must pass validation and review before reaching the main branch. Direct unreviewed changes to the main branch are not permitted.

## 6. Scope and Limitations

This assignment uses a local Git environment to demonstrate the repository workflow. Branch protection will be simulated locally and is not connected to a production repository.