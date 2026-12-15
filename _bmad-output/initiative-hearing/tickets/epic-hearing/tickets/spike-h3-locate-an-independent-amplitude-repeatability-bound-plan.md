---
title: H3 · Locate an independent amplitude repeatability bound
ticket: 4
status: in-review
covers:
- E01-REQ-03
invariants:
- INV-1
- INV-2
- INV-3
okrs:
- OKR-1
context:
- _bmad-output/initiative-hearing/tickets/epic-hearing/epic-hearing.md
files:
- hypotheses/README.md
- hypotheses/decisions.md
- hypotheses/h3.csv
- hypotheses/h3.md
- tests/test_h3.py
---

# H3 · Locate an independent amplitude repeatability bound

## Plan

Screen published mouse wave I amplitude repeatability estimates against the six-month comparison at 90 dB. Record units, instrument, animal identifiers and study independence.

## Acceptance

Link each eligible estimate to its source and compare with the required correction across the justified calibration range. Record missing inputs if no estimate qualifies.

## Evidence

make verify passed, including the inverse-budget boundary tests and 51 audited Lean results. python -B hypotheses/decisions.py --qiang verified the omission summaries against the S1 workbook. Broader search requests failed, so the screen uses the four successful queries in hypotheses/h3.md. The one-week ICC and between-animal SD provide no eligible absolute cap. Calibration, matched repeat identifiers and joint error limits remain missing.
