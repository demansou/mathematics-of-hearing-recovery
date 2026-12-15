---
title: H4 · Find a within-tissue response series
ticket: 3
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
- _bmad-output/initiative-hearing/tickets/epic-signaling/epic-signaling.md
files:
- hypotheses/README.md
- hypotheses/decisions.md
- hypotheses/h4.csv
- hypotheses/h4.md
- tests/test_h4.py
---

# H4 · Find a within-tissue response series

## Plan

Screen published measurements for three ordered inputs in one tissue, one oriented endpoint and a common equilibrium window.

## Acceptance

Document inclusion decisions and intervals for every retained comparison. Apply the no-rebound test or give the specific exclusion reason.

## Evidence

make verify passed, including all ten ordered triples, two digitization tolerances and 51 audited Lean results. The Figure 5 HUVEC series has no resolved rebound. Common equilibrium and simultaneous uncertainty remain unverified. The kidney figure download failed, so exclusion uses the methods and caption. See hypotheses/h4.md for the search and reading assumptions.
