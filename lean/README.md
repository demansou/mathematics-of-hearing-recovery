# Lean 4 proofs of the hearing recovery model

Can the total signal alone tell us whether the modeled deficit ever exceeds a cutoff? [The counterexample](Hearing.lean#L297) proves that **no rule using only the total can always answer this question**, even when the experiment lasts just two time units.

Take equal repair and damage rates of 1, zero initial deficit and a cutoff of 1/3. The signal is constant on each of two unit intervals.

| Schedule | First interval | Second interval | Total exposure | Does the deficit exceed 1/3? |
| --- | ---: | ---: | ---: | --- |
| Front-loaded | 1 | 0 | 1 | Yes, already at time 1 |
| Uniform | 1/2 | 1/2 | 1 | No, at every time in [0, 2] it stays below 1/3 |

The first trajectory reaches $(1-e^{-2})/2$ at time 1, which exceeds $1/3$ because $e^2>3$. Under constant half drive the equilibrium is $1/3$, approached from below. The proof uses exact real numbers. It requires no samples or numerical solver. Crossing this mathematical cutoff does not establish permanent damage.

## Check locally

Install [Elan](https://lean-lang.org/install/) and Git. From the repository root run the following commands. The first run downloads Lean 4.36.0 and pinned Mathlib dependencies.

```sh
cd lean
lake exe cache get Mathlib.Analysis.SpecialFunctions.ExpDeriv Mathlib.Analysis.SpecialFunctions.Log.Deriv Mathlib.Analysis.Calculus.Deriv.MeanValue Mathlib.Tactic.LinearCombination Mathlib.Tactic.Linarith Mathlib.Tactic.FieldSimp Mathlib.Tactic.Ring Mathlib.Tactic.Positivity Mathlib.Tactic.NormNum
lake build
lake env lean Audit.lean
```

The cache command saves compilation time. The proofs use Lean and Mathlib alone. [Audit.lean](Audit.lean) prints the axiom dependencies of 51 results. Each used at most the standard foundations `propext`, `Classical.choice` and `Quot.sound`. There are no admitted proofs or project-specific axioms.

## Molecular interactions and nearest neighbors

[Graph.lean](Hearing/Graph.lean) uses integer coordinates and finite graph certificates from [Snapshot.lean](Hearing/Snapshot.lean). It checks the nearest pair for adenosine, a common 4 Å neighborhood across four structures, cutoff sensitivity at Ser279, a shortest citation route and the leading reference-overlap score. See [methods and limits](../research/README.md) for the boundary between extracted data and proofs.

[Molecular.lean](Hearing/Molecular.lean) derives agonist occupancy from a conserved receptor pool and competitive equilibrium. The theorem `coupled_flow` applies the original ODE solution to an explicit occupancy-based input. The theorems `lower_iff`, `fixed_support` and `reversal` distinguish fixed support from a simultaneous change in two pathways. These are conditional statements about the model.

## What changes across studies?

[Transfer.lean](Hearing/Transfer.lean) adds nine theorems to accompany the [research atlas](../atlas/README.md).

- `ambiguous`, `decode`, `feasible` and `sensitivity` show when two normalized observations separate two nonnegative components and how errors grow as the two latency weights converge.
- `comparison`, `increasing_iff` and `turning_example` couple injury and support to one ligand input using the equilibrium from Molecular.lean. They give an exact finite comparison, a necessary and sufficient condition for global strict increase on nonnegative inputs, and an example of a rise followed by a fall.
- `interaction` and `mediation` derive different sign tests when the background is fixed and when it changes linearly with receptor activity.

The graph and workbook calculations for this extension are checked separately by [verify.py](../atlas/verify.py). The proofs concern the model equations.

## Which hypotheses can the measurements distinguish?

[Hypotheses.lean](Hearing/Hypotheses.lean) adds seven results for [H2 and H3](../hypotheses/README.md). Here A is amplitude loss, T is delay and c is a positive conversion factor. The components remain nonnegative.

- `negative_loss` excludes an exact split for negative A. `row_interval` gives the allowed calibration range for positive delay.
- `common_interval` intersects the ranges at attained extrema. `calibration_exists` eliminates the unknown scale for positive losses and delays. The code requires an index attaining each extreme.
- `example_excluded` rules out r = 1/4 for the two rational input pairs at 5.6 and 11.3 kHz. [check.py](../hypotheses/check.py) checks the inputs separately against the workbooks.
- `offset_bound` bounds a delay correction. `masking_iff` gives the smallest amplitude correction budget when the apparent loss is nonpositive and the scaled delay is nonnegative.

## How can a new observation challenge a hypothesis?

[Decisions.lean](Hearing/Decisions.lean) adds six results for the [follow-up analysis](../hypotheses/decisions.md).

- H3 uses `common_budget`, `six_month_budget` and `switch_scale` to bound frequency-specific corrections under one common cap. The four pairs of numbers are supplied as inputs.
- H4 uses `no_rebound` to exclude a non-rise followed by a strict rise at three ordered inputs in one fixed model.
- H5 uses `discordance` to characterize a nondecreasing fixed-background response coupled with a falling responsive-mediator prediction.
- H6 uses `fourth` to derive a fourth observation from the first three under a shared recurrence.

## Guide to the working paper

In [Hearing.lean](Hearing.lean), the repair and damage rates are `a` and `b`, the signal is `u`, cumulative exposure is `E`, and the deficit is `D`. The equation is $D'=bu-(a+bu)D$. The index $D$ is a theoretical proxy. No claim about the validity of a biological mechanism follows from checking these implications.

| [Paper](../recovery.pdf) | Checked statement |
| --- | --- |
| p. 3, constant input | [Solution and bounds](Hearing.lean#L40). The formula solves the ODE, stays in the unit interval for nonnegative time from valid initial data, and differences decay by the homogeneous factor. |
| p. 3, zero input | [Recovery](Hearing.lean#L77). Deficit tends to zero. An initially positive deficit stays positive at any finite time. |
| p. 4, Theorem 2 | [Midpoint inequality](Hearing.lean#L99) and [5 dB example](Hearing.lean#L117). For the illustrative triplet 40, 55, 90, each concave fit has at least one error of 5 dB or more. The triplet is an input to the proof. |
| p. 5, Theorem 3 | [Exposure bounds](Hearing.lean#L201) and [two block identities](Hearing.lean#L244). The integrating factor controls the final deficit from both sides. |
| p. 6, Theorem 4 | [Budget bound](Hearing.lean#L351) and [attaining stages](Hearing.lean#L393). Write the cap as the full-drive deficit at time h. Full drive until h and the stated holding drive thereafter reach and maintain the cap. |
| p. 7, timing | [Exact counterexample](Hearing.lean#L297). The simpler parameters above give a separate example of the same timing effect. |
| p. 8, Proposition 5 | [Rate identification](Hearing.lean#L419). A strictly decreasing triple satisfying the exponential recurrence determines the decay rate and limiting value. |

## Scope of the formalization

The paper allows arbitrary measurable signals. The Lean exposure and budget proofs cover trajectories continuous on the closed interval and differentiable on the interiors of finitely many pieces. Rates may vary inside a piece. Switches require continuity of the states only. The local hypotheses explicitly include the exposure bounds $0 ≤ E(t) ≤ t$, a drive in $[0,1]$, and the two differential equations. For the budget proof the partition is split at the full-drive hitting time.

The general existence and uniqueness result for measurable signals, arbitrary weighted mixtures, the optional permanent component, and the statistical and biological interpretations remain outside these proofs.
