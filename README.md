# Mathematics of Hearing Recovery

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
