# Which observations would change the model?

[Hypothesis register](README.md) · [First comparisons](evidence.md) · [Formal rules](../lean/Hearing/Decisions.lean) · [BMad review queue](../_bmad-output/initiative-hearing/initiative-hearing.md)

**The strongest immediate challenge is the 8 kHz comparison.** At six months, the erythrocyte A₂B deletion group in [Qiang, Manalo et al.](https://doi.org/10.1371/journal.pbio.3001239) shows a longer mean wave I latency and a higher mean amplitude than controls. Both directions survive every omission of one value per group at that frequency. This is a constraint on an exact fit to the sample. The authors found no significant genotype difference in amplitude.

## H3

### How much would the amplitude measurement have to change?

Consider the same four frequencies at 90 dB. Amplitude loss A is control minus deletion. Delay T is deletion minus control. At each frequency, recalculate A after dropping each possible pair of one observation per group. The same five animals can contribute to several comparisons. The 25 omissions are sensitivity checks on a single contrast.

| Frequency | Full loss A | Range of A after omissions | Negative losses | Full delay T |
|---|---:|---:|---:|---:|
| 8 kHz | −0.139662 | −0.267498 to −0.015258 | 25 / 25 | 0.056 ms |
| 16 kHz | −0.021492 | −0.174138 to +0.133715 | 13 / 25 | 0.062 ms |
| 24 kHz | −0.081526 | −0.252020 to +0.104695 | 20 / 25 | 0.046 ms |
| 32 kHz | −0.012470 | −0.038770 to +0.015895 | 20 / 25 | 0.046 ms |

The minimum six-month delay after the same omission procedure is positive at all four frequencies. At 8 kHz it is 0.0175 ms. No nonnegative split $A=J+S$ can reproduce negative A, even if the timing equation includes an extra delay.

Now permit a separate nonnegative amplitude correction at each frequency, with one common upper bound B. Let $c>0$ convert milliseconds to workbook amplitude units. From [masking_iff](../lean/Hearing/Hypotheses.lean), the smallest feasible bound for the full sample is

$$
B_{min}(c)=\max_i(cT_i-A_i)=\max(0.056c+0.139662,\ 0.062c+0.021492).
$$

The 8 kHz requirement dominates the 24 and 32 kHz requirements for every positive c. It determines the bound up to $c=19.695$. Above that point 16 kHz determines it. At the crossover both are equal. For example, the arbitrary choice $c=1$ requires at least 0.195662 amplitude units.

**Decision.** An independent repeatability bound below the required correction across all plausible calibrations would challenge the bounded-correction explanation. A larger bound would only show compatibility. We have no independent calibration or repeatability bound in this comparison. Do not transfer a scale from the 80 dB CMT1A study. The [independent repeatability screen](h3.md) derives the feasible scale range for a future cap and explains why the mouse retest ICC cannot supply one.

## H4

### A dip followed by a rebound would exclude the two-pathway equation

For the common-input equilibrium in [H4](README.md#h4), take three ordered inputs $0≤x<y<z$. Use the same tissue, positive baseline and injury rates, nonnegative support gain, positive response scales and a fixed endpoint oriented toward greater deficit. All parameters stay constant across the three inputs. The new [no_rebound theorem](../lean/Hearing/Decisions.lean) states

$$
D^*(y)≤D^*(x)\quad\Longrightarrow\quad D^*(z)≤D^*(y).
$$

The pairwise rise test is $P(x,y)>0$, with $P(x,y)=akℓ(ℓ+x+y)+[(a+g)k-gℓ]xy$. The identity $zP(x,y)-xP(y,z)=akℓ(z-x)(ℓ+y)>0$ rules out a nonpositive first comparison followed by a positive one.

| Observed pattern | Interpretation under those assumptions |
|---|---|
| Rise then fall | Consistent with H4 and challenges the monotone rival. Other mechanisms could generate the same shape. |
| Fall or exact plateau then rise | Incompatible with this two-pathway equilibrium for every permitted parameter choice. |
| Rise at both steps | No turn identified in that range. A later decline remains possible. |
| Unresolved ordering | Do not assign a direction to the uncertain step. |

For simultaneous intervals, let L and U denote lower and upper endpoints. A sufficient exclusion rule is $U_y≤L_x$ and $L_z>U_y$. A resolved peak requires $L_y>\max(U_x,U_z)$. These conservative rules require all permitted values to agree. Overlap alone cannot establish a plateau. The interval examples in [decisions.py](decisions.py) are synthetic software checks.

**Evidence screen.** The frozen atlas contains 57 A₂B records tagged lung, 35 tagged kidney and 5 tagged skin, with overlapping tags. Three illustrative abstract checks give different endpoints.

| Study | Reported observation | Missing link to H4 |
|---|---|---|
| [Airway liquid regulation](https://doi.org/10.1165/rcmb.2007-0450oc) | NECA concentration and airway surface liquid height | A prespecified mapping from height to steady deficit, with matched uncertainty |
| [Kidney collecting duct cells](https://doi.org/10.1161/hypertensionaha.109.143404) | Adenosine and short-circuit current | Evidence that the transport readout measures equilibrium deficit in this model |
| [Mouse skin](https://doi.org/10.1016/j.biopha.2024.116401) | Barrier changes with agonist and antagonist exposure | A comparable three-point equilibrium series for one input, with simultaneous uncertainty |

**Decision.** The three abstracts do not resolve H4. A kidney current, airway liquid height and skin barrier measure cannot form a single series. The [full-text follow-up](h4.md) checks all ten triples from one five-dose adenosine series. Its descriptive bands leave the equilibrium test open.

## H5

### When do the mediator models disagree?

Only two records in the frozen graph carry both A₂B and TGF-β1 tags. [Lung cells](https://doi.org/10.3389/fphar.2018.00054) and [kidney glomeruli](https://doi.org/10.1016/j.febslet.2009.09.003) motivate distinct hypotheses. For marker $M(z,t)=pz+qt-hzt$ with $z<w$, a fixed background predicts no fall while the responsive model predicts a fall exactly when

$$
ht≤p\quad\text{and}\quad p+qs<h[t+s(z+w)].
$$

For the atlas illustration, $z=0,w=1,p=q=0.5,h=1,t=0.4,s=0.8$. The predicted changes are +0.1 at fixed background and −0.3 with a responsive mediator. These are dimensionless examples. If $s=0$ the models coincide.

**Decision.** Prioritize matched time courses with receptor activity, mediator levels and the same marker. Require externally estimated parameters and a held-out comparison where the criteria disagree. The two source studies cannot settle this jointly.

## H6

### Predict before inspecting a fourth reading

For a declining series under unchanged conditions with equal time steps, estimate $ρ=(y_1-y_2)/(y_0-y_1)$. Require an initial decline and $0<ρ<1$. The exact common-multiplier recurrence then forces

$$
y_3=y_2+ρ(y_2-y_1).
$$

For example, illustrative readings 0.8, 0.5 and 0.35 imply $ρ=0.5$ and a prediction of 0.275. If the first two readings coincide, the formula is undefined. If their difference is close to measurement error, the inferred multiplier can be unstable.

**Decision.** Neither the two ages in Qiang’s comparison nor a withdrawal-to-recovery switch in [Manalo’s dissertation](https://digitalcommons.library.tmc.edu/utgsbs_dissertations/1033/) supplies four equally spaced readings under one unchanged condition. A prospective test remains open.

## Reproduce the review

From the repository root, run the following with Python 3.12 and assertions enabled. The optional workbook check uses openpyxl 3.1.5.

```sh
python hypotheses/check.py
python -B hypotheses/decisions.py --scale 1
python -B hypotheses/decisions.py --qiang /path/to/pbio.3001239.s006.xlsx
```

The last command checks [omissions.csv](omissions.csv) against [Qiang et al., S1 Data](https://doi.org/10.1371/journal.pbio.3001239.s006), Fig 1, columns B–F, rows 103–106 and 115–118. The latency omission bounds are in [contrasts.csv](contrasts.csv). Computed summaries are derived under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [Lean audit](../lean/README.md) covers the mathematical rules. Workbook extraction, literature interpretation and biological validity remain separate.
