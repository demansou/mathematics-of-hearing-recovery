# What can the hearing recovery figures tell us?

The plotted hearing thresholds show large differences between mouse groups. For two nerve-fiber comparisons, **the reported p-values can be reconstructed by counting each plotted marker separately**. The figures do not show which markers came from the same mouse. That missing link limits what we can infer about differences between animals.

This independent, AI-assisted analysis uses Jeanne Manalo’s [2020 dissertation](https://digitalcommons.library.tmc.edu/utgsbs_dissertations/1033/). Her [first-author article with colleagues](https://doi.org/10.1096/fj.202000939R) describes related findings about hearing, nerve structure and aging in its [published abstract](https://pubmed.ncbi.nlm.nih.gov/33131093/). Only the abstract was available for the journal article. **All figure numbers, methods and page references here belong to the dissertation.** Whether the final article used the same data or analysis remains open.

## Counting nerve-fiber measurements

NF200 is a marker of nerve fibers. The methods describe three per group and a two-tailed Mann–Whitney test for measurements of stained area. We read the centers of each NF200 marker from the PDF and asked what that test would yield **if each dot were independent**.

| Comparison in plotting order | Reported n per group | Plotted points | U for first group | Reported p | Reconstructed p |
|---|---:|---:|---:|---:|---:|
| Figure 16, p. 32, resumed therapy vs withdrawal | 3 | 12 vs 22 | 200 | 0.0134 | 0.013403 |
| Figure 33, pp. 63–64, aged wild type vs aged Adora2b knockout | 3 | 10 vs 10 | 6 | 0.0003 | 0.000325 |

**Why the unit matters.** With one summary for each of three independent animals per group, there are only $\binom{6}{3}=20$ ways to assign group labels to the six ranks. Complete separation can occur in either direction. The smallest attainable exact two-sided Mann–Whitney p-value is therefore $2/20=0.10$. Neither reported value is attainable with that test on three summaries per group. This bound is specific to the exact rank test.

Several measurements can come from one mouse. Treating correlated observations as independent can understate uncertainty. The numerical agreement above suggests one possible calculation. It cannot identify the actual analysis settings or the biological unit of each point. To assess the result at the animal level, a reviewer would need the mapping from each measurement to its animal, ear, section and image, along with the original analysis. That would allow a comparison of animal summaries or an analysis accounting for clustering.

### Checks on the reconstruction

- **Plot accuracy.** In Figures 10, 16, 22 and 33, each NF200 group’s marker mean and standard error agree with its drawn bars within 0.1 PDF point. The script checks each marker separately, including markers sharing an x coordinate.
- **Sensitivity.** The closest between-group vertical gaps were 0.076 and 0.156 PDF point in Figures 16 and 33. Moving every marker in one group up 0.1 point and every marker in the other down 0.1 point, then reversing the shifts, gave p-values of 0.01200–0.01340 and 0.000206–0.000325 respectively. These are two measurement scenarios, without a confidence level.
- **Shared controls.** The 22 withdrawal-group NF200 values in Figure 10 agree in plotting order with those in Figures 16 and 22 to within 0.0005 on the normalized area scale. A common control group is plausible. Avoid counting these comparisons as independent replications without sample identifiers.

## Hearing thresholds and adenosine

An auditory brainstem response threshold is the sound level at which a response can be detected. A higher threshold indicates poorer hearing. Each row below subtracts the second group from the first within one plot. Values are approximate differences in dB SPL. The digits shown allow comparison with the script output. The original threshold test used 5 dB steps.

| Dissertation figure and comparison | 4 kHz | 8 kHz | 16 kHz |
|---|---:|---:|---:|
| 3, pp. 19–20, withdrawal vs continuous PEG-ADA | 31.65 | 40.80 | 44.18 |
| 13, p. 29, withdrawal vs resumed PEG-ADA | 20.00 | 35.00 | 30.00 |
| 19, p. 42, withdrawal vs PSB1115 treatment | 4.01 | 22.99 | 16.01 |
| 27, p. 58, aged wild type vs aged Adora2b knockout | 25.00 | 28.75 | 37.50 |

The Figure 13 values reproduce the rounded comparisons in the [working paper](../recovery.pdf). The Figure 12 timeline and Figure 13 caption describe one week of resumed therapy. A sentence on p. 29 says two weeks. The journal abstract states a two-week **withdrawal** interval. It does not specify the duration after resumption. The endpoint comparison cannot establish a recovery rate or supply independent follow-up observations for [H6](../hypotheses/README.md#h6). Measurements at 90 dB may reflect the upper test limit.

In the separate adenosine panel of Figure 3, the four groups each show four points. A four-group Tukey comparison of withdrawal versus continuous PEG-ADA gives approximately **p = 0.00166**, which rounds to the caption’s 0.0017. This calculation tests numerical consistency under a plausible method. It cannot validate the assay or identify the original analysis settings.

## Reproduce the calculations

The [Python script](../tools/recovery_figures.py) reads vector paths with [NoFake at 8b16d82](https://github.com/LagouSage/NoFake/tree/8b16d823d00d1d2a0130602b74bf0444f703d7e1). It checks the dissertation’s SHA-256 digest before using PDF page numbers, path indices and axis calibrations specific to this edition. No source PDF or workbook is redistributed.

Run from the repository root on Linux. The example uses a temporary directory outside the checkout. Review NoFake’s setup script before running it. It installs its own Python environment and dependencies.

```bash
work=$(mktemp -d)
git clone https://github.com/LagouSage/NoFake.git "$work/NoFake"
git -C "$work/NoFake" checkout --detach 8b16d823d00d1d2a0130602b74bf0444f703d7e1
(cd "$work/NoFake" && sh scripts/setup.sh)
curl -fLsS 'https://digitalcommons.library.tmc.edu/cgi/viewcontent.cgi?article=2085&context=utgsbs_dissertations' -o "$work/manalo.pdf"
"$work/NoFake/.venv/bin/python" -B tools/recovery_figures.py "$work/manalo.pdf" --nofake "$work/NoFake"
```

For the two NF200 comparisons, the script rejects tied ranks. It counts all label assignments by recurrence and compares the exact two-sided probability with SciPy. The [offline tests](../tests/test_recovery_figures.py) check the recurrence against direct enumeration for small samples and verify the two reported calculations. Run them without NoFake or the PDF with `python -m unittest discover -s tests -p test_recovery_figures.py`.

These checks concern the public figures and conditional arithmetic. They do not establish a causal mechanism, a clinical effect or responsibility for any reporting difference.
