---
title: "Catalog the published baseline"
ticket: 1
status: in-review
covers: ["E01-REQ-01"]
invariants: ["INV-1", "INV-2", "INV-3"]
okrs: ["OKR-1"]
context: ["_bmad-output/initiative-repository/initiative-repository.md"]
files: ["README.md", "docs/research.md", "docs/baseline.md", "docs/baseline.csv"]
---

# Catalog the published baseline

## Plan

The inventory shall identify every inherited path by digest, purpose and source revision.

## Acceptance

Check all 62 paths against the source tree and confirm that every historical link still resolves.

## Evidence

Matched 62 tracked paths and their Git blob IDs to the published tree at 568c1d0. Kept public research files in place and moved the long guide to docs/research.md. The final integration check covers links to the contributor tooling.
