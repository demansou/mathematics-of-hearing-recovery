---
type: initiative
title: Make research changes reproducible and reviewable
status: in-progress
okrs: [OKR-1, OKR-2]
sources: [README.md, _bmad-output/initiative-hearing/initiative-hearing.md]
risk: medium
---

# Make research changes reproducible and reviewable

## Outcome

A contributor can start from a known release, select a scoped BMad ticket, run the relevant checks and hand a reviewer the exact files and results. This initiative governs how work ships. The [hearing initiative](../initiative-hearing/initiative-hearing.md) owns the scientific questions.

## OKRs

| ID | Measure | Baseline | Target |
|---|---|---|---|
| OKR-1 | Coverage of the imported repository | No inventory | Every tracked path at 568c1d0 has a digest and a purpose |
| OKR-2 | Reproducibility | Separate manual commands | One check for process and data, one for Lean, and no changes outside a plan |

## Capabilities

| ID | Outcome | Owner | Measure |
|---|---|---|---|
| CAP-1 | [Baseline and intake](tickets/epic-baseline/epic-baseline.md) | 1 | OKR-1 |
| CAP-2 | [Verification and delivery](tickets/epic-verification/epic-verification.md) | 2 | OKR-2 |

## Invariants

- **INV-1** — The repository shall preserve existing evidence links and distinguish inherited work from new execution records.
- **INV-2** — The workflow shall separate review status from scientific confirmation.
- **INV-3** — The workflow shall give every change a ticket, scope and verification record.

## Done when

- A checkout can list both initiatives and validate their requirement coverage.
- A contributor can plan and start work, submit evidence and demonstrate a failed scope check.
- A reviewer can reproduce the data checks and Lean audit and inspect the exact baseline.
- The public repository explains how to propose a change and how reviewers record a decision.

## Boundaries

The baseline is the published Git tree at [568c1d0](https://github.com/demansou/mathematics-of-hearing-recovery/commit/568c1d0c85f2ae6f4e312bad7bf4cd5855652d3e). No research finding changes in this migration. Hosting permissions, branch protection, licensing of original work and scientific sign-off remain with the maintainers.
