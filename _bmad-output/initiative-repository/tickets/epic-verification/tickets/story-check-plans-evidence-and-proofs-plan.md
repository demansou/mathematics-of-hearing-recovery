---
title: Check plans, evidence and proofs
ticket: 1
status: in-review
covers:
- E02-REQ-01
invariants:
- INV-1
- INV-2
- INV-3
okrs:
- OKR-2
context:
- _bmad-output/initiative-repository/initiative-repository.md
files:
- .gitattributes
- Makefile
- tests/test_workflow.py
- tools/verify.py
---

# Check plans, evidence and proofs

## Plan

If a file changes outside an updated plan, then the change check shall fail.

## Acceptance

Run coverage, negative tests, the graph and workbook summary checks, the simulations and the Lean axiom audit.

## Evidence

Six workflow regressions passed, including unplanned and stale changes, missing context and unexpected axioms. Reproduced the simulation, both graphs, both workbook checks and all 51 Lean audits. Final links are checked with the contributor entry points in 2.2.
