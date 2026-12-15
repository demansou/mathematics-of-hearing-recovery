# Which parts of the hearing model carry across studies?

**Research register v1 · Exploratory · Independent, AI-assisted work**

[First results and calculations](evidence.md) · [Decision rules and missing evidence](decisions.md) · [BMad initiative](../_bmad-output/initiative-hearing/initiative-hearing.md) · [Lean proofs](../lean/Hearing/Hypotheses.lean) · [Evidence atlas](../atlas/README.md)

**Start with timing.** Jeanne M. Manalo and colleagues reported hearing loss, demyelination and benefit from A₂B antagonism in [ADA-deficient mice](https://doi.org/10.1096/fj.202000939R). In [Qiang, Manalo et al.](https://doi.org/10.1371/journal.pbio.3001239), losing A₂B in red blood cells was associated with longer auditory nerve response latency at six months. Different compartments, exposures and outcomes make both results possible. The immediate question is how much we can infer from latency when amplitude behaves differently.

| Order | Hypothesis | Current evidence | Next decision |
|---|---|---|---|
| 1 | [H1](#h1) · Age and erythrocyte A₂B | Positive age contrasts in four sample means, sensitive to omissions | Seek independent, animal-level replication |
| 2 | [H2](#h2) · Shared calibration | Seven means allow only a limited weight range | Test an independently chosen weight and scale |
| 3 | [H3](#h3) · Delay without amplitude loss | [Mouse retests](h3.md) report reliability without an absolute error cap | Seek independent tone-burst agreement limits |
| 4 | [H4](#h4) · Opposing signaling pathways | [Five endothelial means](h4.md) fall in order | Require steady-state evidence and simultaneous intervals |
| 5 | [H5](#h5) · TGF-β1 as modifier or mediator | Different studies motivate different roles | Look for both quantities in one context |
| 6 | [H6](#h6) · Recovery at a constant rate | Three readings can identify a model, a fourth can challenge it | Find an independent recovery trajectory |

The ordering favors observations already available for checking and questions that discriminate between explanations. H4–H6 can proceed independently. Every hypothesis is a proposal developed after examining the literature. The [pilot](evidence.md) is exploratory and does not serve as prospective confirmation.

## H1

### Does the erythrocyte A₂B latency gap grow with age?

Let $T_m(f)$ be the difference in mean auditory brainstem response (ABR) wave I latency between erythrocyte-specific deletion and control mice at age $m$, measured at frequency $f$ and 90 dB, with $m$ measured in months. Define $I(f)=T_6(f)-T_2(f)$. The candidate prediction is a positive equally weighted average of $I$ over 8, 16, 24 and 32 kHz. The rival predicts a zero or negative average. A genotype difference at six months alone cannot establish this interaction.

**Test.** For an independent, comparable dataset, compute each animal’s four-frequency mean and estimate the genotype-by-age contrast. Preserve pairing if the same animals appear at both ages. Check thresholds, censoring and missing responses before interpreting latency. Use a two-sided 95% interval based on animal-level variation with the appropriate pairing. An interval wholly above zero supports the direction, one wholly at or below zero challenges it, and an interval spanning zero leaves it open. Report each frequency as secondary. The published summaries cannot settle the mechanism or establish individual deterioration.

## H2

### Can one weight and one calibration explain all frequencies?

For the two-month [CMT1A mouse comparison](https://doi.org/10.1172/jci.insight.180315) at 80 dB SPL, define amplitude loss $A$ as wild type minus CMT1A and delay $T$ as CMT1A minus wild type. Assume nonnegative timing and synaptic contributions $J,S$ that may vary by frequency. Let $c>0$ convert units and $0≤r<1$ be a relative delay weight shared across frequencies.

$$
A=J+S,\qquad cT=J+rS.
$$

**Prediction.** One pair $(r,c)$ satisfies $rA≤cT≤A$ at every frequency. The rival permits different calibrations or a missing contribution. For positive inputs, let $q=A/T$. Across frequencies a shared scale exists exactly when $r≤\min(q)/\max(q)$. This identifies a range. Infinitely many decompositions can fit inside it.

**Test.** Freeze an external calibration before evaluating a new cohort. A row outside the feasible region for every value in its simultaneous uncertainty region challenges that calibration. Compatibility leaves other explanations open. If the calibration is unknown, report the feasible set. A freely chosen weight of zero can always fit positive rows with a small enough scale. The atlas value of 0.25 was an illustration.

## H3

### Does a delay require a detectable amplitude loss?

Use H2’s signs within each cohort. At six months in the [erythrocyte study](https://doi.org/10.1371/journal.pbio.3001239), all four sample contrasts have $T>0$ and $A<0$. No nonnegative split reproduces a negative loss exactly. The authors found no significant genotype difference in amplitude. Sampling noise and recording variation remain credible explanations.

**Competing models.** An added delay term $d$ gives $cT=J+rS+d$. It can explain excess delay for $A≥0$ when $cT-A≤d≤cT-rA$. It cannot repair a negative $A$. Alternatively, suppose a bounded amplitude correction $0≤g≤B$ makes $A+g=J+S$. For $A≤0$ and $cT≥0$, a solution exists exactly when $B≥cT-A$. This minimum correction describes a modeling requirement. It does not estimate physiological gain.

**Test.** Establish the calibration and a plausible error bound independently, using existing repeat measurements within the same recording setup. Compare the required correction against that bound across a joint uncertainty region for amplitude and delay. If every allowed correction fails, reject this bounded explanation. If some fit, report ambiguity. Never infer that a hidden gain exists simply because it restores a fit.

## H4

### Can the effect of a common signal reverse within one tissue?

[Chronic lung inflammation](https://doi.org/10.1172/jci27303), [acute lung injury](https://doi.org/10.1172/jci34203) and [skin barrier findings](https://doi.org/10.1016/j.biopha.2024.116401) motivate competing pathways. With shared input $x$, define injury drive $u=x/(k+x)$ and support $v=x/(ℓ+x)$. The modeled deficit is $D^*=bu/(a+gv+bu)$ for $a,b,k,ℓ>0$ and $g≥0$. The strict-increase condition is $gℓ≤(a+g)k$ by [increasing_iff](../lean/Hearing/Transfer.lean). H4 predicts a rise followed by a fall in a specified context. The rival predicts monotone increase.

**Test.** Require an existing series with ordered inputs, common tissue, endpoint orientation, observation window and evidence of equilibrium. Fix three input levels before examining the response. A positive first difference and negative second difference with joint uncertainty excluding zero challenge monotone increase. A monotone observed segment cannot rule out a turn outside its range. Comparing different organs or combining antagonists and agonists on one concentration axis cannot answer H4.

## H5

### Is TGF-β1 a background modifier or a responsive mediator?

[Human lung epithelial cells](https://doi.org/10.3389/fphar.2018.00054) motivate a modifier model. [Diabetic rat glomeruli](https://doi.org/10.1016/j.febslet.2009.09.003) motivate a responsive mediator. For the same hypothetical marker $M(z,t)=pz+qt-hzt$, compare receptor activity $z<w$. With fixed mediator $t$, the marker falls iff $p<ht$. With mediator $t+sz$, it falls iff $p+qs<h[t+s(z+w)]$. These [criteria](../lean/Hearing/Transfer.lean) can agree.

**Test.** Look for a single dataset measuring receptor activity, mediator and the same downstream marker over time. Estimate coefficients on one subset. Score the predicted direction in held-out observations where the two models disagree. A reproducible wrong direction challenges that model. Without measurements that separate those predictions, leave both open. Covariation alone cannot establish causal mediation. No transfer to the cochlea is assumed.

## H6

### Can one rate predict a fourth recovery observation?

[Manalo’s dissertation](https://digitalcommons.library.tmc.edu/utgsbs_dissertations/1033/) motivates a recovery question. For four equally spaced readings of one declining endpoint under unchanged conditions, define $ρ=(y_1-y_2)/(y_0-y_1)$. A constant positive rate and affine readout require $0<ρ<1$ and predict $y_3=y_2+ρ(y_2-y_1)$. The competing explanation allows a changing rate or a nonlinear readout.

**Test.** Select a stable recovery window before estimating $ρ$. Fit only the first three observations, propagate measurement uncertainty, then compare the held-out fourth against the prediction interval. A resolved violation challenges the common-rate model. Near-zero initial change, a protocol switch or inadequate timing leaves the test unresolved. The [identification theorem](../lean/Hearing.lean#L419) assumes exact recurrence. It cannot infer permanent injury from a finite plateau.

## How this work is managed

The [BMad ticket tree](../_bmad-output/initiative-hearing/initiative-hearing.md) tracks three epics and six research questions. The register is the scientific specification. Each revision should keep its question ID, record the data version and identify whether the evidence informed model selection or tested a frozen prediction. Proposed decisions await scientific review. No authorship or endorsement by the cited investigators is implied.
