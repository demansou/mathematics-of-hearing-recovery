---
type: epic
title: Distinguish timing changes from amplitude loss
parent: initiative-hearing
covers: [CAP-1]
okrs: [OKR-1]
invariants: [INV-1, INV-2, INV-3]
sources: [hypotheses/README.md]
companions: [hypotheses/evidence.md]
after: []
refined: true
risk: high
---

# Distinguish timing changes from amplitude loss

## Description

This epic covers H1, H2, H3 in the [research register](../../../../hypotheses/README.md). Each question has a corresponding [test specification](tickets/tickets.toml).

## Outcome

A reader can check which hearing observations a shared calibration can reproduce.

## OKRs

| ID | Measure | Baseline | Passable | Good | Excellent | How Measured | Owning Children |
|---|---|---|---|---|---|---|---|
| OKR-1 | Auditable hypotheses | 0 registered | 3 with a decision rule | All with source checks | All with independent tests | Review each evidence revision | S1, S2, S3 |

## Invariants

- **INV-1** — The analysis shall distinguish sample arithmetic, conditional theorems and population hypotheses.
- **INV-2** — The analysis shall retain each source, comparison direction and measurement context.
- **INV-3** — If required data are absent, then the report shall mark the test unresolved.

## Requirements

- **E01-REQ-01 (OKR-1)** — When a reader compares age groups, the analysis shall display genotype differences by frequency and an omission analysis.
- **E01-REQ-02 (OKR-1)** — When all losses and delays are positive, the analysis shall report the feasible weight interval and its sensitivity to each frequency.
- **E01-REQ-03 (OKR-1)** — If loss is negative and delay is nonnegative, then the model shall flag incompatibility and report the minimum masking correction.

## Story Coverage Matrix

| Story | Question | Requirements covered | Binding invariants | OKRs moved |
|---|---|---|---|---|
| S1 | [H1 · Check the age contrast](../../../../hypotheses/README.md#h1) | E01-REQ-01 | INV-1, INV-2, INV-3 | OKR-1 |
| S2 | [H2 · Bound a shared calibration](../../../../hypotheses/README.md#h2) | E01-REQ-02 | INV-1, INV-2, INV-3 | OKR-1 |
| S3 | [H3 · Distinguish two explanations for delay](../../../../hypotheses/README.md#h3) | E01-REQ-03 | INV-1, INV-2, INV-3 | OKR-1 |

## Done when

- Recover the four age contrasts in microseconds and identify which keep their sign under deletion of one observation per group.
- Reproduce the exact upper bound and the failed quarter-weight example. Check each of seven omissions.
- Compare the required correction with an independent bound or record that the bound is missing.

- [ ] Review assumptions and missing evidence against the source studies.

## Boundaries

This epic evaluates testability. A mathematical compatibility result cannot establish a biological mechanism.

## References

- [Parent initiative](../../initiative-hearing.md)
- [Pilot results](../../../../hypotheses/evidence.md)
