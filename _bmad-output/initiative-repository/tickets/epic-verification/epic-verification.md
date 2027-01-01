---
type: epic
title: Verification and delivery
parent: initiative-repository
covers: [CAP-2]
okrs: [OKR-2]
invariants: [INV-1, INV-2, INV-3]
sources: [_bmad-output/initiative-repository/initiative-repository.md]
risk: medium
refined: true
---

# Verification and delivery

## Outcome

A reviewer can reproduce the checks and detect work outside the declared plan.

## OKRs

OKR-2 in the [repository initiative](../../initiative-repository.md) governs this epic.

## Requirements

- **E02-REQ-01 (OKR-2)** — If a file changes outside an updated plan, then the change check shall fail.
- **E02-REQ-02 (OKR-2)** — The repository shall provide contributor guidance, review templates and an automated entry point for checks.

## Story Coverage Matrix

| Ticket | Outcome | Requirement |
|---|---|---|
| 2.1 | Check plans, evidence and proofs | E02-REQ-01 |
| 2.2 | Route contributions through review | E02-REQ-02 |
| 2.3 | Trace claims to verification commands | E02-REQ-02 |

## Done when

- Run coverage, negative tests, the graph and workbook summary checks, the simulations and the Lean axiom audit.
- Exercise a proposed change against the base, check workflow syntax and record hosted automation availability.
