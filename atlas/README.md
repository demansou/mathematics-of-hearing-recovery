# Two routes from hearing loss to molecular signaling

[Four-page illustrated atlas](atlas.pdf) · [Offline interactive atlas](atlas.html) · [Lean 4 theorems](../lean/Hearing/Transfer.lean) · [Group means](abr.csv)

Download **atlas.html** with GitHub’s **Download raw file** button and open it in a browser. Choose **New myelin papers** for the first route or **Distant A₂B matches** for the second. Each paper opens a detail panel with a shortest path from Manalo, its incoming and outgoing links, and shared references. Click a path ID to follow it. The later sections have adjustable models. **Save graph JSON** exports the frozen data.

## 1. Which studies distinguish different causes of a weak nerve response?

[Manalo et al. 2020](https://doi.org/10.1096/fj.202000939R) → [Wan & Corfas 2017](https://doi.org/10.1038/ncomms14487) ← [Budak et al. 2021](https://doi.org/10.1371/journal.pcbi.1008499) ← [Cassinotti et al. 2024](https://doi.org/10.1172/jci.insight.180315)

Each arrow means **cites**. Cassinotti also cites Wan directly. Wan connects nerve timing to heminode disruption after transient demyelination. Budak simulated two mechanisms, while Cassinotti reported mouse auditory brainstem responses (ABR) in a separate neuropathy model.

The leading three additions tagged **Myelin**, ranked by reference similarity to Manalo, show why it is useful to read past the top match.

| Work | Shared references | Cosine | Reason to read |
|---|---:|---:|---|
| [Manalo dissertation](https://digitalcommons.library.tmc.edu/utgsbs_dissertations/1033/) | 45 | 0.601 | Closely related experiments from the same project |
| [Developmental shaping of node of Ranvier geometry](https://doi.org/10.1016/j.celrep.2024.114651) | 3 | 0.048 | Geometry and maturation of spike timing |
| [Contrasting mechanisms for hidden hearing loss](https://doi.org/10.1371/journal.pcbi.1008499) | 2 | 0.039 | Amplitude and timing distinguish simulated mechanisms |

**Data check.** In [Cassinotti’s supporting workbook](https://insight.jci.org/articles/view/180315/sd/2), the first sheet provides the two-month measurements. We used columns D–U for wild type and V–AC for CMT1A, with rows 83–89 for threshold, 97–103 for wave I amplitude and 104–110 for latency. The latter two are measured at 80 dB SPL. Each [CSV](abr.csv) mean includes numeric zeroes and omits empty cells. The article gives study design and inferential analyses. Our descriptive comparison uses no hypothesis test. Repeated frequencies are not independent replications.

At 16 kHz, threshold differs by 0.28 dB, while mean amplitude is 1.551 versus 1.381 µV and latency 1.580 versus 1.675 ms. In the illustrative model, two normalized readings obey $A=J+S$ and $L=J+rS$. For a known $0≤r<1$ a nonnegative split is possible exactly when $rA≤L≤A$. As $r$ approaches one, small delay errors strongly affect the inferred split. The published measurements supply no calibration from physical units to these latent variables. Many other mechanisms can change ABR.

## 2. Where do the same molecules appear?

| Shared term | Evidence outside the hearing literature | Modeling consequence |
|---|---|---|
| PSB-1115 | [Rat bladder relaxation](https://doi.org/10.1111/j.1742-7843.2010.00554.x) and [Manalo’s dissertation](https://digitalcommons.library.tmc.edu/utgsbs_dissertations/1033/) both discuss this antagonist. The bladder record has no direct citation to or from the first set. | Keep receptor engagement separate from the tissue readout. |
| BAY 60-6583 and PSB-1115 | [Skin barrier](https://doi.org/10.1016/j.biopha.2024.116401) and [kidney ischemia](https://doi.org/10.1371/journal.pmed.0050137) experiments report protection in specific contexts. [Cherchi](https://doi.org/10.1002/glia.24593) reports divergent myelin measures under BAY 60-6583. | Specify the endpoint and allow injury and support to coexist. |
| A₂B | [Chronic ADA deficiency](https://doi.org/10.1172/jci27303) and [acute ventilator injury](https://doi.org/10.1172/jci34203) show different effects in mouse lung. [Erythrocytes](https://doi.org/10.1371/journal.pbio.3001239) add a protective context relevant to hearing. | The direction of an intervention cannot be inferred from the receptor name. |
| A₂B and TGF-β1 | [Human lung cells](https://doi.org/10.3389/fphar.2018.00054) and [rat glomeruli](https://doi.org/10.1016/j.febslet.2009.09.003) are both in the distant subset. The first study varied the background, the second examined mediator release. | Compare a fixed modifier with a mediator that depends on receptor activity. |

**A common input.** Substitute $u=x/(k+x)$ and $v=x/(ℓ+x)$ into the [original equilibrium](../lean/Hearing/Molecular.lean) $D^*=bu/(a+gv+bu)$. With $a,b,k,ℓ>0$ and $g≥0$, strict increase over all nonnegative inputs holds exactly when $gℓ≤(a+g)k$. At $a=b=k=1$, $g=4$, $ℓ=10$, the deficit rises from $11/41$ to $2/7$ then falls to $10/43$ at inputs 1, 2 and 10. This illustrative reversal requires no change to the receptor binding law.

**A second signal.** For a hypothetical marker $M(z,t)=pz+qt-hzt$, an increase from $z$ to $w$ lowers the marker exactly when $p<ht$. Letting the mediator level follow $t+sz$ changes the condition to $p+qs<h[t+s(z+w)]$. Neither biological study fits this equation. The two contexts motivate separate assumptions. There is no claim that these pathways cause hearing loss in humans.

## Sampling and reproducibility

The 15 December 2026 [OpenAlex](https://openalex.org/) snapshot contains **1,178 distinct work IDs and 7,254 directed citations**. This is a bounded discovery sample. Different versions may have separate IDs.

1. Start with the [301-record graph](../research/README.md). Expand one citation step each way around Xu (W2916710245), Wan (W2587964467), Vlajkovic (W4310215443), Cherchi (W4401134603) and Long (W2757504816). The union has 976 records. Keep every indexed edge within the final sample, omitting self-links.
2. Independently run the eight title and abstract queries in [acquire.py](acquire.py). Each returns up to 40 records in descending citation count. The four organ queries combine adenosine and A2B with kidney, lung, intestine or bone. Others cover BAY 60-6583, NECA with A2B, PSB-1115 and adenosine deaminase with fibrosis. This favors older and highly cited studies.
3. For additions only, require a dictionary match for A₂B, ADA, BAY 60-6583, NECA or PSB-1115. Restrict to article, review, preprint or dissertation records. Exclude combined text over 5,000 characters to limit full-text contamination and exclude W2012205832 because the title and abstract concern different papers. This adds 202 records. TGF-β1 is an exploratory tag. All rules are in [build.py](build.py).
4. The **23 distant records** must have abstract text and indexed references, lack hearing and myelin tags and have no direct citation either way with any of the 976. They can have indirect paths or shared references. Sixteen mention A₂B. This is a local definition of distance.
5. The 13 overlapping topic tags use titles and available abstracts. Of all records, 326 lack abstract text and 38 lack indexed references. Mentions can be incidental or misindexed. Read source studies before interpreting any association. No systematic quality or retraction screen was applied across the full sample.

Similarity is reference-set cosine against Manalo using all indexed references, including references outside the sample. Empty lists score zero. Ties sort by OpenAlex ID. Breadth-first search ignores direction only for distance, then restores citation arrows. The data embedded in the HTML include the number of indexed references (`n`), IDs shared with Manalo (`shared`), in-sample citations (`out`), multi-label `tags` and `mol`, zero-based query indices and inclusion group. Abstract text is omitted.

**Verify the frozen version** from this directory with `python verify.py` using Python 3.12 and no dependencies. The checks cover graph consistency, selected citation and molecule links, distant membership and agreement between the embedded means and CSV. For the independent mathematics follow the [Lean instructions](../lean/README.md).

**Refresh the metadata** in a separate checkout with a new, empty cache. OpenAlex access limits and metadata change over time. The script checks the workbook hash and selected relationships. Regeneration replaces the embedded data and CSV. Recheck snapshot-specific counts, examples, dates and tests before updating the narrative and printing a new PDF.

```sh
python -m pip install openpyxl==3.1.5
python acquire.py /tmp/hearing-atlas-cache
python build.py /tmp/hearing-atlas-cache
python verify.py
```

Independent AI-assisted analysis. The original investigators receive credit for their research. This extension implies no endorsement or clinical recommendation.
