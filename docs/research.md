# Can cumulative exposure predict recovery?

**Independent mathematical working paper · Version 1.0 · Not peer reviewed**

[Read the paper (PDF)](../recovery.pdf) · [Evidence map (PDF)](../context.pdf) · [3D receptor viewer](../context.html) · [Lean 4 proofs](../lean/README.md) · [LaTeX source](../recovery.tex) · [Explore the model](../explorer.html) · [Download the simulated trajectories](../trajectories.csv)

If two systems receive the same total signal, can one cross a damage threshold while the other stays below it? When repair continues during exposure, the answer can depend on timing. This study derives the exact range of exposures for which that happens in a simple model of cochlear injury and repair.

![Four simulations with equal integrated drive. Early and late blocks reach the same peak, while uniform and minimum-peak histories stay below the illustrative cutoff.](../histories.png)

## Which hypotheses survive comparison?

[Six research hypotheses](../hypotheses/README.md) · [First checks against two mouse studies](../hypotheses/evidence.md) · [What would rule out a model?](../hypotheses/decisions.md) · [BMad research plan](../_bmad-output/initiative-hearing/initiative-hearing.md) · [Calibration proofs](../lean/Hearing/Hypotheses.lean)

Two observations constrain the next round of modeling. In Qiang and Manalo’s erythrocyte study, the difference in wave I latency between genotypes grew with age in the sample means, while amplitude did not show a significant genotype difference. In a separate CMT1A study, fitting all seven frequency means with one calibration restricts the relative delay weight to at most 0.129644… under the proposed two-component model. These exploratory checks motivate independent tests of timing and measurement error.

## Explore hearing research in two directions

[Four-page atlas](../atlas/atlas.pdf) · [Interactive graph](../atlas/atlas.html) · [Methods and sources](../atlas/README.md) · [Nine additional Lean proofs](../lean/Hearing/Transfer.lean)

The atlas follows citations around Jeanne Manalo’s work, then searches for the same molecules in other tissues. It contains **1,178 records and 7,254 directed citations**. Download the HTML and open it locally to filter by topic, compare reference lists or change the mathematical assumptions.

- **Hearing and myelin.** Why can two groups have similar hearing thresholds but different nerve responses? A linked mouse dataset illustrates the question. The model gives the exact conditions under which amplitude and delay separate two contributions.
- **A₂B across tissues.** When can one signal drive both injury and protection? A two-pathway model gives a precise condition for an increasing deficit. Studies of TGF-β1 in lung and kidney motivate a second model that distinguishes a fixed background from a mediator that responds to receptor activity.

## What the model says

Let $D$ represent a hypothetical deficit in myelin integrity, $u$ the normalized damaging signal, and $\alpha$ and $\beta$ positive rates. The model is

$$
D'(t) = \beta u(t)(1-D(t)) - \alpha D(t), \qquad 0 \le u(t) \le 1.
$$

- **Recovery.** With zero drive, the deficit decays exponentially. Permanent damage would require a further biological assumption.
- **Timing.** For fixed total exposure and duration, putting all the signal at the start minimizes the final deficit. Placing it at the end maximizes it.
- **Crossing a cutoff.** Theorem 4 gives the greatest total exposure possible without exceeding a specified limit. The numerical example on page 7 compares four histories with the same exposure.

All rates, limits and simulations are illustrative. The model has no validated conversion to hearing loss in decibels and provides no clinical guidance.

## From a binding pocket to the recovery model

[Research graph and methods](../research/README.md) · [Illustrated note](../research/molecular.pdf) · [Interactive molecular viewer](../research/molecular.html)

The citation graph connects Manalo’s hearing study to an A₂B structure through work on myelination and ligand binding. The molecular graph compares four structures. In the adenosine-bound model, Lean checks that the shortest receptor–ligand heavy-atom distance is between Asn254 OD1 and adenosine N6. A separate [binding proof](../lean/Hearing/Molecular.lean) derives receptor occupancy and shows how reduced injury signaling and reduced support can have opposing effects. Distances alone do not establish these functional effects.

## Machine-checked mathematics

[Lean 4 proof guide](../lean/README.md) · [Theorems](../lean/Hearing.lean) · [Axiom audit](../lean/Audit.lean)

The Lean project checks selected results from the paper without Python. One exact example shows that two schedules with identical exposure can fall on opposite sides of a cutoff. The exposure bounds are checked for continuous trajectories with finitely many differentiable pieces. The paper treats a broader class of measurable inputs. The mathematical proofs leave the biological assumptions open to experimental testing.

## Experimental motivation

This work draws on Jeanne M. Manalo’s research in mice with adenosine deaminase deficiency. The working paper compares a prediction of the model to approximate readings from Figure 11 of her dissertation and summarizes the group differences in Figure 13. These readings come from the published plots. The dissertation data are limited to approximate plot readings.

1. Jeanne Manalo (2020). [Elevated Cochlear Adenosine Causes Hearing Loss Via Adora2B Signaling](https://digitalcommons.library.tmc.edu/utgsbs_dissertations/1033/). PhD dissertation, MD Anderson UTHealth Graduate School of Biomedical Sciences.
2. Jeanne M. Manalo et al. (2020). [Adenosine A2B receptor: A pathogenic factor and a therapeutic target for sensorineural hearing loss](https://doi.org/10.1096/fj.202000939R). *The FASEB Journal*, 34(12), 15771–15787.

The mathematical manuscript, simulations and explorer were developed with AI assistance. The cited researchers receive credit for the experimental work. No authorship or endorsement of this independent analysis by those researchers is implied.

## Adenosine and hearing across studies

[Read the three-page evidence map](../context.pdf) or download [context.html](../context.html) and open it locally to compare ages and rotate the receptor. The viewer is self-contained.

![Human A2B receptor with bound adenosine in gold, based on PDB 8HDP](../receptor.png)

The map compares the 2020 findings with the red blood cell experiments in [Qiang, Manalo et al. (2021)](https://doi.org/10.1371/journal.pbio.3001239). In their aging comparison, Wave I latency and auditory thresholds gave different answers. The additional two-input model is a hypothesis. It is separate from the simulations in analysis.py.

- The plotted points in the aging comparison come from [S1 Data](https://doi.org/10.1371/journal.pbio.3001239.s006), sheet Fig 1, columns B–F, rows 72–75, 78–81, 84–87 and 90–93 for thresholds, and rows 122–125, 128–131, 134–137 and 140–143 for latency. These data are replotted under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The viewer calculates unweighted means of the five values per row. In contrast, the working paper’s trajectories.csv contains only simulated values.
- The viewer uses coordinates from [Cai et al. (2022)](https://doi.org/10.1038/s41421-022-00503-1), [PDB 8HDP](https://www.rcsb.org/structure/8HDP). The embedded data include the receptor alpha carbons and the bound adenosine heavy atoms in a rotated and translated frame. The receptor trace is interpolated between resolved neighbors. The ligand is drawn in front for visibility. No inference about hearing outcomes follows from the structure alone.

## Try the interactive example

Download [explorer.html](../explorer.html) using GitHub’s **Download raw file** button and open it locally in a browser. The simulation runs offline. Keep the default rates and change total signal from 1 to 2.30 and then to 0.40 to see all three crossing regimes.

## Reproduce the calculations

Run commands from the repository root.

Use Python 3.12 and the packages in [requirements.txt](../requirements.txt). The versions listed are the versions used to check this release.

```sh
python -m pip install -r requirements.txt
python analysis.py
```

The script regenerates the figure PDFs and synthetic CSV. It checks the exact updates against numerical integration and tests the bounds on randomly generated histories with a fixed seed. Run with assertions enabled. Repeated times at segment boundaries record the same state with the drive on each side.

To rebuild the paper, install pdfLaTeX with the packages in [recovery.tex](../recovery.tex), including Palatino and Helvetica fonts, then run twice for bookmarks.

```sh
pdflatex -halt-on-error recovery.tex
pdflatex -halt-on-error recovery.tex
```
