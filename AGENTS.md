# Working in Mathematics of Hearing Recovery

Every change uses a BMad ticket, including documentation, data refreshes, new proofs and maintenance. Follow [CONTRIBUTING.md](CONTRIBUTING.md) and read [project context](_bmad-output/project-context.md).

1. Run `python tools/work.py board`. Reuse a matching ready ticket or plan one in the relevant epic. Give its reference in your progress report. Avoid duplicating work already in review.
2. Before editing artifacts, run `python tools/work.py start <reference> <files...>`. Record the intended outcome, acceptance criterion and exact paths. Amend the plan first if the scope changes.
3. Implement only the scoped work. Preserve public paths, raw-versus-derived distinctions, study context and the pinned toolchain. Never turn a conditional theorem into a medical or causal claim.
4. Run `make check` and `make proofs`. Use a temporary directory for regeneration. Record commands, failures, missing evidence and decisions in the plan. Do not introduce admitted proofs or relax checks to make a change pass.
5. Run `python tools/work.py review <reference> --evidence "..."` and `make scope BASE=<base-commit>`. Include the ticket and its evidence with the change. Respect the user's publishing instructions.
6. Leave work in review until the responsible person records a decision. Open a follow-up ticket if evidence changes the research direction. A repository review is separate from scientific validation.

The tracked BMad store lives under `_bmad-output/`. Use the repository commands and the pinned utilities in `tools/bmad/`. Keep credentials, local dependency caches, third-party workbooks and private correspondence outside the tree.
