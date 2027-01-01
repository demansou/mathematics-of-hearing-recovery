# Mathematics of Hearing Recovery

[![Verification](https://github.com/demansou/mathematics-of-hearing-recovery/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/demansou/mathematics-of-hearing-recovery/actions/workflows/verify.yml) · [Workflow](.github/workflows/verify.yml) · [Research guide](#research-guide)

**Can equal total exposure produce different peak deficits during recovery?**

I’m Daniel, a software engineer seeking independent validation of my analysis. I use AI assistance to turn published claims into explicit assumptions, executable tests and Lean proofs. I welcome checks of the assumptions and counterexamples from people familiar with the experiments.

## Reproduce the checks

Use Python 3.12, Node.js 22+, Git, Make and Elan with the [pinned Lean version](lean/lean-toolchain). Install dependencies in a virtual environment with `python -m pip install -r requirements-dev.txt`. Use the [Lean cache instructions](lean/README.md#check-locally) for the first build. Offline checks use frozen summaries. [Source workbook checks](hypotheses/evidence.md#reproduce-the-checks) require separate inputs.

```sh
make verify
```

A zero exit code means the enabled tests and proof checks passed. A failure means a check needs investigation. Skipped checks and missing observations remain unverified. CI does not rerun NoFake or establish a biological mechanism.

## Acceptance criteria

| Stage | What to check | Evidence |
| --- | --- | --- |
| Specification | Keep the dissertation figures separate from the journal abstract. | [Study and sampling units](docs/recovery-figures.md) |
| Formal verification | Under the stated repair rates, equal totals can fall on opposite sides of a cutoff. | [Lean counterexample](lean/Hearing.lean#L297) · [Assumptions](lean/README.md) |
| Validation | Check the figure calculations against [regression tests](tests/test_recovery_figures.py). | [Pinned NoFake procedure](docs/recovery-figures.md#reproduce-the-calculations) requires the original dissertation separately. |
| Unverified | Which markers share a mouse? | [Figure audit](docs/recovery-figures.md) cannot establish animal-level independence. |

## Research guide

**Independent mathematical research · Lean 4 · Exploratory biological hypotheses**

Can two exposures with the same total signal lead to different recovery outcomes? How can A₂B signaling contribute to injury in one setting and protection in another? This project connects a repair model, research graphs and published mouse measurements to test those questions.

[Working paper](recovery.pdf) · [Research guide](docs/research.md) · [Six hypotheses](hypotheses/README.md) · [Lean proofs](lean/README.md) · [BMad work board](_bmad-output/README.md)

![Four simulated histories with equal integrated drive and different peaks](histories.png)

## Explore the research

| Question | Read | Inspect or reproduce |
|---|---|---|
| How does timing change the peak deficit? | [Working paper, v1.0](recovery.pdf) | [Model explorer](explorer.html) · [LaTeX](recovery.tex) · [Trajectories](trajectories.csv) |
| How many independent observations support the recovery comparisons? | [Dissertation figure review](docs/recovery-figures.md) | [Reproduce with NoFake](docs/recovery-figures.md#reproduce-the-calculations) · [Python](tools/recovery_figures.py) |
| How do red blood cells and the cochlea differ? | [Evidence map](context.pdf) | [A₂B receptor viewer](context.html) |
| Which structures and papers are closest? | [Molecular study](research/molecular.pdf) | [Binding pocket viewer](research/molecular.html) · [Methods](research/README.md) |
| Where else do these molecules appear? | [Four-page atlas](atlas/atlas.pdf) | [Interactive graph](atlas/atlas.html) · [Sampling](atlas/README.md) |
| What would challenge the models? | [Hypothesis register](hypotheses/README.md) | [First comparisons](hypotheses/evidence.md) · [Decision rules](hypotheses/decisions.md) |

Download an HTML file with GitHub’s **Download raw file** button and open it locally. The viewers are self-contained.

## Evidence and limits

The [adoption baseline](docs/baseline.md) includes 1,178 research records, 7,254 directed citations and 51 audited Lean results. The [six hypothesis reviews](_bmad-output/initiative-hearing/initiative-hearing.md#review-queue) distinguish mathematical predictions from exploratory comparisons and missing data. The working paper has not been peer reviewed. The models provide no clinical guidance.

The experimental motivation comes from Jeanne M. Manalo’s [PhD dissertation](https://digitalcommons.library.tmc.edu/utgsbs_dissertations/1033/) and [first-author paper with colleagues](https://doi.org/10.1096/fj.202000939R). This independent analysis was developed with AI assistance. No authorship or endorsement by the cited researchers is implied.

## Work on the project

Begin with the [contributor guide](CONTRIBUTING.md) and choose the [research](_bmad-output/initiative-hearing/initiative-hearing.md) or [repository](_bmad-output/initiative-repository/initiative-repository.md) initiative. Every proposed change gets a BMad ticket, an execution plan and a review record, including corrections to documentation and data.

```sh
python -m pip install -r requirements-dev.txt
python tools/work.py board
make check
make proofs
```

Use Python 3.12, Node.js 22 or later, Git and Make. The proof job additionally uses [Elan and Lean](lean/README.md). See the [changelog](CHANGELOG.md) for the migration and [project context](_bmad-output/project-context.md) for research conventions.
