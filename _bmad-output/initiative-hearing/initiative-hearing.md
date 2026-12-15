---
type: initiative
title: Which hearing and signaling models survive comparison?
okrs: [OKR-1, OKR-2, OKR-3]
sources: [atlas/README.md, lean/README.md, README.md]
companions: [hypotheses/README.md, hypotheses/evidence.md]
risk: high
---

# Which hearing and signaling models survive comparison?

## Description

The [hypothesis register](../../hypotheses/README.md) translates the research atlas into six candidate explanations and specifies what could overturn each. Start with latency because published measurements already put pressure on the amplitude model.

## Outcome

A reader can reproduce the first comparison, identify incompatible assumptions and choose the next evidence search without treating exploratory results as confirmation.

## OKRs

| ID | Measure | Baseline | Passable | Good | Excellent | How Measured | Owning Children |
|---|---|---|---|---|---|---|---|
| OKR-1 | Auditable hypotheses | 0 registered | 3 with a decision rule | All with source checks | All with independent tests | Review each evidence revision | E01 |
| OKR-2 | Auditable hypotheses | 0 registered | 2 with a decision rule | All with source checks | All with independent tests | Review each evidence revision | E02 |
| OKR-3 | Auditable hypotheses | 0 registered | 1 with a decision rule | All with source checks | All with independent tests | Review each evidence revision | E03 |

## Capabilities

| ID | Capability | Owning children | OKRs moved |
|---|---|---|---|
| CAP-1 | [Distinguish timing changes from amplitude loss](tickets/epic-hearing/epic-hearing.md) | E01 | OKR-1 |
| CAP-2 | [Test the transfer of A₂B models](tickets/epic-signaling/epic-signaling.md) | E02 | OKR-2 |
| CAP-3 | [Challenge the recovery trajectory](tickets/epic-recovery/epic-recovery.md) | E03 | OKR-3 |

## Invariants

- **INV-1** — The analysis shall distinguish sample arithmetic, conditional theorems and population hypotheses.
- **INV-2** — The analysis shall retain each source, comparison direction and measurement context.
- **INV-3** — If required data are absent, then the report shall mark the test unresolved.

## Done when

- All six register entries name a rival explanation, a decision rule and an evidence gap.
- A reader can reproduce both workbook comparisons and audit the linked Lean statements.
- Each proposed next test has a defined outcome for missing or inconclusive evidence.

## Boundaries

This initiative covers public evidence and mathematical models. It excludes therapeutic recommendations, new interventions and direct pooling across studies. The initial analysis is exploratory. No independent confirmation or human sign-off is recorded.

## References

- [Research register and priorities](../../hypotheses/README.md)
- [Pilot results and retrospective](../../hypotheses/evidence.md)
- [Ordered epics](tickets/tickets.toml)

## Notes

The ticket structure follows the [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD/tree/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-agent-po/assets). The proposed priorities reflect evidence availability and ability to distinguish mechanisms. A null or inconclusive result is a valid research outcome.
