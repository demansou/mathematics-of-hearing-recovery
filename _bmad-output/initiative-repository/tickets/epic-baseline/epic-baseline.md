---
type: epic
title: Baseline and work intake
parent: initiative-repository
covers: [CAP-1]
okrs: [OKR-1]
invariants: [INV-1, INV-2, INV-3]
sources: [_bmad-output/initiative-repository/initiative-repository.md]
risk: medium
refined: true
---

# Baseline and work intake

## Outcome

A contributor can identify inherited files and plan a new change.

## OKRs

OKR-1 in the [repository initiative](../../initiative-repository.md) governs this epic.

## Requirements

- **E01-REQ-01 (OKR-1)** — The inventory shall identify every inherited path by digest, purpose and source revision.
- **E01-REQ-02 (OKR-1)** — A contributor shall create a ticket, start a scoped plan and record review evidence using the pinned BMad tools.

## Story Coverage Matrix

| Ticket | Outcome | Requirement |
|---|---|---|
| 1.1 | Catalog the published baseline | E01-REQ-01 |
| 1.2 | Run BMad from a fresh checkout | E01-REQ-02 |

## Done when

- Check all 62 paths against the source tree and confirm that every historical link still resolves.
- Exercise intake, start and review on a disposable checkout. Preserve all six research reviews.
