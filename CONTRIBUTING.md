# Contributing through BMad

Start at the [work board](_bmad-output/README.md). This repository uses BMad’s file-based tickets and pinned [official utilities](tools/bmad/README.md). The ticket and its evidence travel in the same Git change as the work. An issue is an intake proposal. A ready ticket defines what to build.

## Set up a checkout

Use Git, Python 3.12, Node.js 22 or later and Make. Install [Elan](https://lean-lang.org/install/) for Lean work. The first proof build downloads the pinned Lean toolchain and Mathlib dependencies. Use the [Mathlib cache command](lean/README.md#check-locally) first to reduce build time.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
make board
```

For ticket operations alone, Python 3.12 and PyYAML 6.0.3 are sufficient. No agent login, hosted tracker, or global BMad installation is needed.

## Clarify and plan

Pick an existing ready item. Otherwise choose an epic, read its requirements and create one story, research spike or bug. Use an existing requirement only if it covers the change. For a new capability, extend the initiative, epic requirements and coverage matrix first.

For example, this command **creates** a documentation ticket. Run it only when taking on that change.

```sh
python tools/work.py plan repository:1 --kind story --risk low \
  --title "Clarify how to resume work" \
  --outcome "A contributor can find an interrupted plan and its current status." \
  --verify "Follow the resume instructions from a clean checkout." \
  --covers E01-REQ-02
```

The command prints the permanent reference. Use `--after 1` for a prerequisite in the same epic, or `--after 1.2` for one in another epic of the same initiative. Never reuse IDs. Missing dependencies block intake. Pending prerequisites block execution. BMad treats an item in review as satisfying an ordinary ticket dependency.

## Start and build

Set `REF` to the printed or selected reference. The following example assumes the new story is `repository:1.3`. Save the base before edits.

```sh
BASE=$(git rev-parse HEAD)
REF=repository:1.3
python tools/work.py start "$REF" CONTRIBUTING.md
```

Open the printed plan and check the acceptance criterion. Supply exact repository-relative paths for every added, edited, deleted or renamed file. List both sides of a rename. Do not use globs. If a new path becomes necessary, amend the plan’s `files` list before changing it. For an in-progress ticket, resume from its existing plan. If a review has already closed, create a new ticket referencing it.

The file layout is `_bmad-output/initiative-*/tickets/epic-*/tickets/`. Each `tickets.toml` orders children. Each `*-plan.md` holds the status, requirements, scope and evidence. Keep the epic’s coverage matrix aligned when extending its requirements. Administrative changes inside the ticket tree are checked by BMad trace and lint. Other files, including the board overview, require a scoped execution record.

## Verify and submit

| Command | What it checks |
|---|---|
| `make work` | BMad trace, missing contexts, status, requirement coverage and specification lint |
| `make data` | Frozen inventory, tool pins, local file links, both graphs, contrast summaries, decision rules and simulation values |
| `make test` | Workflow behavior on temporary Git repositories, including negative tests |
| `make check` | All three checks above, without network access after setup |
| `make proofs` | Lake build with warnings treated as failures, audit completeness and permitted axioms |
| `make verify` | Data, process, tests and proofs |
| `make scope BASE=origin/main` | All changes compared with the chosen Git revision, including untracked files |

The inventory always checks its pinned digest. A clone containing the historical commit also checks all 62 original Git blobs. The simulation runs in a temporary directory. The offline evidence checks use frozen summaries. To check source workbooks, see [data provenance](hypotheses/evidence.md#reproduce-the-checks) and [omission tests](hypotheses/decisions.md#reproduce-the-review).

Run the relevant checks and write the actual outcome. For example, after a successful run use the following sequence.

```sh
make verify
python tools/work.py review "$REF" --evidence "Ran make verify. Checked the resume steps in a clean checkout and confirmed the existing ticket ID was retained."
make scope BASE="$BASE"
```

Scope verification needs a changed plan in review or accepted status, updated evidence and literal file coverage. Use the merge base for a longer-running branch. Commit the ticket tree and files together. Include the reference in the commit subject or pull request. Keep unverified work in progress and record the specific limitation.

## Review and learn

A reviewer checks the diff against the plan, reproduces the result and distinguishes observations, assumptions and mathematical consequences. Record the reviewer’s actual decision and rationale in the plan. Once accepted, the maintainer can mark the ticket done with the native utility. For example, after accepting the illustrative story, run

```sh
python tools/bmad/tickets.py --project-root . mark _bmad-output/initiative-repository 1.3 done
```

For revisions, use the same command with `in-progress` and append fresh review evidence after the changes. If blocked, use `blocked --blocked "reason"`. At epic close, summarize what was learned, update affected hypotheses and file follow-ups before closing the epic. Do not treat merge or automated checks as independent scientific review.

## Automation

[Research verification](.github/workflows/verify.yml) defines separate evidence and Lean jobs. Pull requests compare against the target revision. Pushes to main compare against the previous head. A manual run checks the full baseline without a change range. The workflow uses read-only repository permissions. Enforcing required checks at merge time is a separate repository setting.
