---
type: epic
title: Test the transfer of A₂B models
parent: initiative-hearing
covers: [CAP-2]
okrs: [OKR-2]
invariants: [INV-1, INV-2, INV-3]
sources: [hypotheses/README.md]
companions: [hypotheses/evidence.md]
after: []
refined: true
risk: high
---

# Test the transfer of A₂B models

## Description

This epic covers H4, H5 in the [research register](../../../../hypotheses/README.md). Each question has a corresponding [test specification](tickets/tickets.toml).

## Outcome

A reader can compare two signaling models without importing fitted values across tissues.

## OKRs

| ID | Measure | Baseline | Passable | Good | Excellent | How Measured | Owning Children |
|---|---|---|---|---|---|---|---|
| OKR-2 | Auditable hypotheses | 0 registered | 2 with a decision rule | All with source checks | All with independent tests | Review each evidence revision | S1, S2 |

## Invariants

- **INV-1** — The analysis shall distinguish sample arithmetic, conditional theorems and population hypotheses.
- **INV-2** — The analysis shall retain each source, comparison direction and measurement context.
- **INV-3** — If required data are absent, then the report shall mark the test unresolved.

## Requirements

- **E02-REQ-01 (OKR-2)** — When a study reports matched inputs, the analysis shall compare its response ordering with the two-pathway criterion.
- **E02-REQ-02 (OKR-2)** — When a reader compares mediator assumptions, the analysis shall report both sign criteria and the evidence required to distinguish them.

## Story Coverage Matrix

| Story | Question | Requirements covered | Binding invariants | OKRs moved |
|---|---|---|---|---|
| S1 | [H4 · Test a reversal within a tissue](../../../../hypotheses/README.md#h4) | E02-REQ-01 | INV-1, INV-2, INV-3 | OKR-2 |
| S2 | [H5 · Separate modification from mediation](../../../../hypotheses/README.md#h5) | E02-REQ-02 | INV-1, INV-2, INV-3 | OKR-2 |

## Done when

- Report a within-context interval test for both adjacent contrasts or identify the missing observations.
- Show the fixed and responsive tests for one endpoint and flag any missing mediator measurements.

- [ ] Review assumptions and missing evidence against the source studies.

## Boundaries

This epic evaluates testability. A mathematical compatibility result cannot establish a biological mechanism.

## References

- [Parent initiative](../../initiative-hearing.md)
- [Pilot results](../../../../hypotheses/evidence.md)
