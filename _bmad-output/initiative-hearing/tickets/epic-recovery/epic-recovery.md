---
type: epic
title: Challenge the recovery trajectory
parent: initiative-hearing
covers: [CAP-3]
okrs: [OKR-3]
invariants: [INV-1, INV-2, INV-3]
sources: [hypotheses/README.md]
companions: [hypotheses/evidence.md]
after: []
refined: true
risk: high
---

# Challenge the recovery trajectory

## Description

This epic covers H6 in the [research register](../../../../hypotheses/README.md). Each question has a corresponding [test specification](tickets/tickets.toml).

## Outcome

A reader can test the common-rate recovery model against an independent time point and assess which observations support animal-level comparisons.

## OKRs

| ID | Measure | Baseline | Passable | Good | Excellent | How Measured | Owning Children |
|---|---|---|---|---|---|---|---|
| OKR-3 | Auditable hypotheses | 0 registered | 1 with a decision rule | All with source checks | All with independent tests | Review each evidence revision | S1, S2 |

## Invariants

- **INV-1** — The analysis shall distinguish sample arithmetic, conditional theorems and population hypotheses.
- **INV-2** — The analysis shall retain each source, comparison direction and measurement context.
- **INV-3** — If required data are absent, then the report shall mark the test unresolved.

## Requirements

- **E03-REQ-01 (OKR-3)** — When three equally spaced observations identify a rate, the analysis shall predict the fourth observation before comparing it with data.

- **E03-REQ-02 (OKR-3)** — When a recovery figure includes multiple measurements per animal, the analysis shall distinguish plotted measurements from independent animals and identify missing grouping information.

## Story Coverage Matrix

| Story | Question | Requirements covered | Binding invariants | OKRs moved |
|---|---|---|---|---|
| S1 | [H6 · Predict a fourth observation](../../../../hypotheses/README.md#h6) | E03-REQ-01 | INV-1, INV-2, INV-3 | OKR-3 |
| S2 | What is the unit of observation in the recovery figures? | E03-REQ-02 | INV-1, INV-2, INV-3 | OKR-3 |

## Done when

- Report a prediction with propagated uncertainty or explain which interval or time point is missing.

- Report marker counts, the exact small-sample bound and the evidence needed for inference across animals.

- [ ] Review assumptions and missing evidence against the source studies.

## Boundaries

This epic evaluates testability. A mathematical compatibility result cannot establish a biological mechanism.

## References

- [Parent initiative](../../initiative-hearing.md)
- [Pilot results](../../../../hypotheses/evidence.md)
