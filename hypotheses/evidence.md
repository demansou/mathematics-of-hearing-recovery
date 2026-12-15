# What survived the first checks?

[Six hypotheses](README.md) · [Exact contrasts](contrasts.csv) · [Reproduction script](check.py) · [Formal statements](../lean/Hearing/Hypotheses.lean)

These checks use published mouse group means. They are retrospective. All differences are within study. Changes in the sign of a sample contrast can reflect measurement or sampling variation.

![Only the 8 kHz sensitivity range stays above zero. Every single-frequency omission still excludes a weight of 0.25.](sensitivity.svg)

## H1 · The timing comparison deserves priority

In [Qiang, Manalo et al. (2021), Fig. 1G–H](https://doi.org/10.1371/journal.pbio.3001239), five mice per group contributed to wave I measurements at 90 dB. Here each latency gap is the erythrocyte-specific A₂B deletion group mean minus the same-age control mean. The age contrast subtracts the two-month gap from the six-month gap.

| Frequency | Gap at two months | Gap at six months | Age contrast | Range after omissions |
|---|---:|---:|---:|---:|
| 8 kHz | −56 µs | +56 µs | +112 µs | +5 to +192.5 µs |
| 16 kHz | −14 µs | +62 µs | +76 µs | −40 to +147.5 µs |
| 24 kHz | −28 µs | +46 µs | +74 µs | −22.5 to +150 µs |
| 32 kHz | −32 µs | +46 µs | +78 µs | −17.5 to +150 µs |

The equal-frequency average of the four age contrasts is **+85 µs**. At each frequency, omit one of five observations from each of four groups. The extreme differences across all 625 combinations give the last column. Only the 8 kHz contrast remains positive throughout. These ranges measure sensitivity to omissions. They carry no confidence level. No common animal identity is assumed across rows. Selecting 8 kHz for a retrospective significance test would exploit the result of this screen.

**Decision.** Keep the four-frequency primary contrast. Seek a separate cohort with per-animal identifiers and recording metadata. Preserve the age structure and within-animal frequency dependence. A change in a threshold or missing responses could change which latencies can be measured. Check especially the 32 kHz six-month thresholds, which all equal the 90 dB stimulus in the workbook.

## H2 · A single scale restricts the weight

Using [Cassinotti et al. (2024), Fig. 1](https://doi.org/10.1172/jci.insight.180315), define $q=A/T$ using positive reductions in mean amplitude (µV) and increases in latency (ms) for CMT1A relative to wild type at 80 dB SPL. A calibration $c$ must satisfy $r q≤c≤q$ for each row. The tightest upper bound on $c$ comes from **5.6 kHz**, the tightest lower bound for positive $r$ from **11.3 kHz**.

| Frequency | Loss A (µV) | Delay T (ms) | q (µV/ms) | Maximum r if omitted |
|---|---:|---:|---:|---:|
| 5.6 | 0.0867 | 0.2361 | 0.3671 | 0.1996 |
| 8 | 0.1708 | 0.1228 | 1.3914 | 0.1296 |
| 11.3 | 0.3822 | 0.1350 | 2.8313 | 0.2060 |
| 16 | 0.1693 | 0.0950 | 1.7822 | 0.1296 |
| 22.6 | 0.0628 | 0.1111 | 0.5650 | 0.1296 |
| 32 | 0.0922 | 0.1283 | 0.7186 | 0.1296 |
| 42.25 | 0.1553 | 0.1195 | 1.2998 | 0.1296 |

With all seven frequencies, the permitted interval is

$$
0≤r≤\frac{156/425}{688/243}=\frac{9477}{73100}\approx 0.129644.
$$

At $r=1/4$, the 11.3 kHz observation requires $c≥172/243≈0.708$, while 5.6 kHz requires $c≤156/425≈0.367$. These intervals cannot overlap. The exclusion persists after omitting any one frequency. This is arithmetic on the displayed source precision. It gives no biological upper confidence limit. At 42.25 kHz latency also has fewer observations than amplitude.

**Decision.** Retain the original slider as an abstract example. Before fitting the model to observations, specify the amplitude normalization, latency scale and a biologically motivated range for the weight. Frequency-dependent sensitivity and asynchronous firing can each change the interpretation.

## H3 · What a timing-only correction cannot fix

In Qiang’s six-month comparison, amplitude loss (control minus deletion) is negative at each frequency in the workbook. For instance, at 16 kHz, $A=-0.021492$ in workbook amplitude units and $T=0.062$ ms. Since $J+S≥0$, even an extra delay term cannot make those exact means fit. The authors report **no significant genotype difference in amplitude**. Treating the negative contrast as established physiological amplification would overstate these results.

An amplitude correction would need a bound of at least $0.062c+0.021492$ at 16 kHz. An external calibration and repeatability estimate are missing. This is why H3 remains open. A measurement correction chosen after seeing the mismatch could always absorb it.

## H4–H6 · What to look for next

1. **H4** needs a response series within one tissue. A [skin study](https://doi.org/10.1016/j.biopha.2024.116401) and a [kidney study](https://doi.org/10.1371/journal.pmed.0050137) share compounds. They cannot be ordered as points on one curve.
2. **H5** needs mediator levels and a shared marker in the same system. The lung and kidney reports in the [atlas](../atlas/README.md) suggest rival models but cannot distinguish them jointly.
3. **H6** needs a fourth reading under a stable regime. The plotted withdrawal and recovery examples in the [working paper](../recovery.pdf) are unsuitable for a prospective holdout.

## Reproduce the checks

Run from the repository root. The first command uses the frozen CSV and Python 3.12’s standard library. The second regenerates the figure. The third checks the source workbooks with openpyxl 3.1.5. Run with assertions enabled.

```sh
python hypotheses/check.py
python -B hypotheses/plot.py
python hypotheses/check.py --workbooks /path/to/jci.insight.180315.sdval.xlsx /path/to/pbio.3001239.s006.xlsx
```

- [Cassinotti supporting data](https://insight.jci.org/articles/view/180315/sd/2), first sheet, rows 97–103 and 104–110, columns D–U and V–AC. The script cross-checks the contrasts against [the atlas CSV](../atlas/abr.csv). Numeric zeroes count, blanks do not.
- [Qiang et al., S1 Data](https://doi.org/10.1371/journal.pbio.3001239.s006), Fig 1, B–F, rows 97–100, 103–106, 109–112 and 115–118 for amplitude, and rows 122–125, 128–131, 134–137 and 140–143 for latency. Differences and sensitivity ranges calculated here under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- The script checks file hashes before extraction and computes fractions from the decimal readings. CSV delays and their omission limits use ms. The H1 table converts to µs. The CSV omits omission limits for CMT1A because H2 drops whole frequencies.
- [Lean verification](../lean/README.md) checks the interval, impossibility and correction arguments conditional on their inputs. The script separately checks the observations. Neither establishes causation.

## BMad review

The initial question was whether amplitude and latency identify contributions across contexts. A check against both workbooks moved calibration and measurement error ahead of mechanistic attribution. The next review should prioritize an independent test of H1 and external bounds for H2 and H3. Keep the two molecular directions as competing proposals until the missing measurements are available.

The initiative uses the [official BMad Method ticket conventions](https://github.com/bmad-code-org/BMAD-METHOD/tree/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-agent-po/assets). The six research spikes are [in review](../_bmad-output/initiative-hearing/initiative-hearing.md#review-queue). [Follow-up calculations](decisions.md) cover H3–H6. To check the specifications against the same revision, point BMAD_SRC at that checkout and run the following from this repository with Python and PyYAML.

```sh
scripts="$BMAD_SRC/skills/method/bmod-method/scripts"
tree="_bmad-output/initiative-hearing"
python "$scripts/tickets.py" --project-root "$PWD" trace "$tree"
python "$scripts/tickets.py" --project-root "$PWD" status "$tree"
python "$scripts/spec_lint.py" --fail-on-findings "$tree"
```
