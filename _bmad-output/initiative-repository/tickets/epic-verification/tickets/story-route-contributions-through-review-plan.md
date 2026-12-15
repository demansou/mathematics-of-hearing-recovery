---
title: Route contributions through review
ticket: 2
status: in-review
covers:
- E02-REQ-02
invariants:
- INV-1
- INV-2
- INV-3
okrs:
- OKR-2
context:
- _bmad-output/initiative-repository/initiative-repository.md
files:
- .github/ISSUE_TEMPLATE/work.yml
- .github/PULL_REQUEST_TEMPLATE.md
- .github/workflows/verify.yml
- AGENTS.md
- CHANGELOG.md
- CONTRIBUTING.md
---

# Route contributions through review

## Plan

The repository shall provide contributor guidance, review templates and an automated entry point for checks.

## Acceptance

Exercise a proposed change against the base, check workflow syntax and record hosted automation availability.

## Evidence

Parsed the issue form and two-job workflow, checked action pins and read-only permissions, and ran make verify successfully. The GitHub run is checked separately after publication. The repository does not change protected-branch settings.
