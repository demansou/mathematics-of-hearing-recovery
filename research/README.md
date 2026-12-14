# Which research connects hearing to the A₂B binding pocket?

[Read the illustrated note](molecular.pdf) · [Download the interactive graph and pocket viewer](molecular.html) · [Lean proofs](../lean/Hearing/Graph.lean) · [Binding model](../lean/Hearing/Molecular.lean)

Download the HTML with GitHub’s **Download raw file** button and open it locally. You can browse all 33 shortest routes, change the seed or title filter, rotate four ligand models, select a residue and vary the contact cutoff. The viewer runs offline. Follow the links to read the original publications.

## A shortest route with experimental relevance

[Manalo et al. (2020)](https://doi.org/10.1096/fj.202000939r) ← [Cherchi et al. (2024)](https://doi.org/10.1002/glia.24593) → [Thimm et al. (2013)](https://doi.org/10.1021/bi3012065) ← [Cai et al. (2022)](https://doi.org/10.1038/s41421-022-00503-1)

Each arrow means **cites**. Cherchi connects A₂B to two measures of myelination in a neuron and oligodendrocyte precursor coculture. Thimm studied ligand-specific binding and signaling in cells. Cai resolved adenosine in the human A₂B binding pocket. This three-edge path was selected for its relevance among 33 equally short paths in the local graph. It does not identify a specific cochlear cell type or establish a molecular cause of hearing loss in people.

## Nearest papers

The unfiltered search considers all 78 direct citation neighbors of the Manalo paper. The first three by cosine similarity are below. Click each paper to check its scope.

| Paper | Relationship | Shared references | Cosine |
| --- | --- | ---: | ---: |
| [Metabolomic and molecular insights into sickle cell disease and innovative therapies](https://doi.org/10.1182/bloodadvances.2018030619) | Manalo cites it | 9 | 0.149 |
| [Sustained elevated adenosine and chronic pain](https://doi.org/10.1016/j.celrep.2016.05.080) | Manalo cites it | 6 | 0.094 |
| [Purinergic Signalling in the Cochlea](https://doi.org/10.3390/ijms232314874) | Cites Manalo | 7 | 0.087 |

The cochlea review ranks first among the **15 citing works**. For earlier hearing experiments, see [Xu et al. (2019)](https://doi.org/10.3389/fimmu.2019.00416). Shared bibliography favors research communities that use similar sources. Neither similarity nor a short path measures study quality.

### Graph construction

The 2026-12-14 [OpenAlex](https://openalex.org/) snapshot uses four seeds. The first is Manalo (W3094766103). The others are Cai (W4312212530), [Chen](https://doi.org/10.1126/sciadv.add3709) (W4312179380) and [Qiang](https://doi.org/10.1371/journal.pbio.3001239) (W3171797675). We took one citation step in each direction using the OpenAlex works filters `cited_by` and `cites`, joined on work ID, then retained all reported citations between the resulting 301 records. There were 1,220 directed edges. For path length only, each edge can be traversed in either direction. No global shortest-path or exhaustive literature claim is intended.

For each direct neighbor j of seed i, let R denote the full set of indexed outgoing references. The score is the size of their intersection divided by the square root of the product of their two set sizes. An empty set scores zero. Ties use ascending OpenAlex ID. The optional title filter searches for hearing, cochlea, auditory or myelin as case-insensitive substrings. Title filters can miss relevant studies.

In [snapshot.json](snapshot.json) each record stores its full reference count (`n`), within-graph targets (`refs`) and the shared IDs for each seed in order (`common`). The four seed records include all their indexed references. Counts are those in the returned records, which can differ from a database’s displayed citation counts. OpenAlex bibliographic metadata are CC0.

## Molecular graph

We compared every modeled receptor-chain heavy atom with every heavy atom of the designated ligand. Each residue contributes a single edge if its shortest distance is at most the chosen cutoff. Shell membership is geometric. The identity of the closest atom pair need not be the identity of a hydrogen-bond pair.

| PDB | Ligand in chain R | Receptor atoms × ligand atoms | Residues within 4 Å | Ser279 minimum |
| --- | --- | ---: | ---: | ---: |
| [8HDP](https://www.rcsb.org/structure/8HDP) | Adenosine, ADN 401 | 2166 × 19 | 10 | 3.84 Å |
| [7XY7](https://www.rcsb.org/structure/7XY7) | NECA, NEC 501 | 2189 × 22 | 12 | 3.04 Å |
| [8HDO](https://www.rcsb.org/structure/8HDO) | BAY 60-6583, I5D 408 | 2135 × 27 | 17 | 4.86 Å |
| [7XY6](https://www.rcsb.org/structure/7XY6) | BAY 60-6583, I5D 501 | 2212 × 27 | 17 | 5.06 Å |

All four models place **Thr89, Phe173, Met182, His251, Asn254 and Ile276** within 4 Å of their ligand. The two BAY structures differ in which other residues meet the cutoff. Read [Cai, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9794776/) alongside [Chen, Figs. 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9788782/). The apparent precision comes from a calculation on deposited coordinates at 2.87–3.26 Å resolution. A cutoff is a modeling choice. The heavy-atom graph alone does not measure affinity, folding, signal strength or a treatment response.

The input parser uses the archive PDB format, chain R, ATOM records for the protein and HETATM records with the indicated ligand code. It excludes H and D. It works in integer thousandths of an ångström and compares squared Euclidean distances without rounding. The snapshot stores the PDB SHA-256 hashes, ligand atoms and nearest pairs within 5 Å plus Ser279. Atom arrays contain residue label, atom name, x, y and z. The viewer uses a 1.94 Å cutoff for illustrative ligand sticks. Those sticks have no role in contact detection.

## What is verified?

[Graph.lean](../lean/Hearing/Graph.lean) checks the minimum over all 41,154 supplied 8HDP atom pairs, the shared residue list and Ser279 cutoff comparisons from extracted per-residue minima, the selected shortest-path witness, and the leading score from the 78 supplied overlap rows. [Molecular.lean](../lean/Hearing/Molecular.lean) proves consequences of a one-site equilibrium and an explicit efficacy assumption. It imports the original dynamics, so the concentration-based model inherits the verified deficit bounds. A separate comparison gives the exact balance required for an improvement when both injury drive and support change.

The Lean kernel does not verify the source databases, the extraction, or the completeness of the snapshot. The number of tied routes and the citing-only ranking are calculated separately in JavaScript. The papers support comparing cell contexts. The two-input repair law is an independent mathematical proposal.

## Reproduce

Use Node.js 22 or later for the graph and [Lean 4](../lean/README.md) for the proofs. From this directory, run the offline checks.

```sh
node verify.mjs
cd ../lean
lake build
lake env lean Audit.lean
```

For a **fresh** data retrieval, use a separate checkout. Run `node build.mjs /path/to/cache` in the research directory with curl installed. The script reads existing source files in the cache or downloads missing ones, rewrites snapshot.json, the embedded data in molecular.html and the generated Lean file, and stops if the one-page query limit is no longer sufficient. New citations may change the results. Recheck the assertions, narrative, PDF and proof certificates before publishing changes. To reproduce the PDF, print the HTML at its default settings in Chromium with background graphics and CSS page size enabled.

The original hearing experiments and structural studies are credited to the linked authors. This independent, AI-assisted research note is not peer reviewed.
