---
title: Check the unit of observation in recovery figures
ticket: 2
status: in-review
covers:
- E03-REQ-02
invariants:
- INV-1
- INV-2
- INV-3
okrs:
- OKR-3
context:
- _bmad-output/initiative-hearing/tickets/epic-recovery/epic-recovery.md
files:
- README.md
- docs/recovery-figures.md
- tests/test_recovery_figures.py
- tools/recovery_figures.py
---

# Check the unit of observation in recovery figures

## Plan

Reconstruct public dissertation figures and distinguish tests on plotted points from inference across animals.

## Acceptance

Check the source digest, reproduce two NF200 comparisons with NoFake, verify the exact rank bound independently and explain what remains unresolved.

## Evidence

Ran tools/recovery_figures.py on the digest-checked dissertation using NoFake 8b16d82. Figures 16 and 33 yielded U = 200 and 6. Dynamic counting and SciPy agreed. Shifting markers by 0.1 PDF point in opposite directions changed ranks but left both probabilities below 0.10. The two-sided three-per-group bound follows from 20 allocations. The mapping to animals and final journal analysis remain unavailable. Keep animal-level inference open. No change to H6. Ran make check (13 tests passed) and make proofs (51 audited results).
