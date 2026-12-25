# Choosing an expectation model

Two branches of a gene tree can independently acquire the same amino
acid at the same site simply because some sites change often. To
estimate how much convergence exceeds this background,
[`csubst search`](https://github.com/kfuku52/csubst/wiki/csubst-search) compares the number of shared
changes inferred from the sequences with the number predicted by an
**expectation model**.

For the usual `any2spe` statistic, CSUBST makes this comparison twice.
It counts nonsynonymous changes to the same amino acid (N) and
synonymous changes to the same codon (S). The observed counts OCN and
OCS sum support for shared changes across sites. ECN and ECS are the
corresponding expected counts. Dividing each observed count by its
expectation and taking the ratio gives `ωC = (OCN / ECN) / (OCS / ECS)`.

## Choosing the background

Use the default `--expectation_method codon_model` to predict changes
from the fitted evolutionary process. Use the experimental
`--expectation_method urn` to estimate how often changes would coincide
at the same sites given the amount of change inferred on each branch.

Both approaches use a [codon model](https://github.com/kfuku52/csubst/wiki/Choosing-a-codon-model) to
reconstruct substitutions. Holding `--iqtree_model` and its fitted
parameters fixed lets you isolate the effect of changing the expectation.

The urn treats eligible sites as items with different probabilities of
being chosen. For each destination, CSUBST estimates how often all
branches would choose the same sites. The `--asrv` setting controls
how the urn accounts for rate variation across sites.

| Setting | How it predicts overlap at the same sites |
| --- | --- |
| `codon_model` | Uses the fitted substitution matrix Q, branch lengths, inferred parental states and site-rate probabilities to predict changes along each branch. |
| `urn --asrv empirical_all` | Keeps each branch's observed N and S totals separately. Allocates those totals to destinations and sites using opportunities learned across eligible branches. |
| `urn --asrv each` | For `any2spe`, keeps each branch's observed totals by destination and estimates destination-specific site weights. This conditions on which states the branches reached as well as how much they changed. |

Observed totals can be fractional because they sum [posterior
probabilities](https://github.com/kfuku52/csubst/wiki/Joint-endpoint-posteriors) of substitutions.
With `empirical_all`, all eligible branches contribute to learning the
background, including focal branches listed in a foreground file. A pattern
concentrated on those branches can therefore raise its own expectation.
For a branch pair, `--asrv empirical` splits the branches into four folds
and trains only on folds that contain neither member of the pair. It also
changes how N and S totals are assigned.

Since CSUBST 1.19.16, both empirical urn modes learn the N site profile
from nonsynonymous changes alone by default (`--urn_n_site_rates n`).
This profile determines how sites are weighted for N changes. Use
`--urn_n_site_rates ns` to reproduce the previous N+S profile, learned
from both nonsynonymous and synonymous changes. Both settings use combined
N+S exposure to estimate amino acid route rates and treat S changes the
same way. You can set this option explicitly only when `--asrv` resolves
to `empirical_all` or `empirical`.
See [urn assumptions and calibration](https://github.com/kfuku52/csubst/blob/master/docs/URN_CALIBRATION.md).

## Comparing four expectation settings for one branch pair

The [phosphoglycerate kinase (PGK) example](https://github.com/kfuku52/csubst/wiki/csubst-dataset)
uses 33 vertebrate sequences aligned over 417 codons and a rooted
gene tree. The supplied foreground file selects branch 23, leading to
one opossum gene copy, and branch 51, leading to the common ancestor
of eight placental mammal sequences.

All four searches use the same fitted `ECMK07_GY0K+F+R4` parameters.
For branches 23 and 51, the observed counts stay at **OCN = 5.062 and
OCS = 11.869**. Only the predicted background changes.

| Expectation | ECN | ECS | dNC = OCN/ECN | dSC = OCS/ECS | ω<sub>C</sub> = dNC/dSC |
| --- | ---: | ---: | ---: | ---: | ---: |
| Codon model | 0.355 | 10.279 | 14.246 | 1.155 | 12.337 |
| Urn, `empirical_all`, N-only profile (`n`, default) | 1.264 | 7.972 | 4.004 | 1.489 | 2.689 |
| Urn, `empirical_all`, previous N+S profile (`ns`) | 0.655 | 7.972 | 7.723 | 1.489 | 5.187 |
| Urn, `each` | 0.227 | 0.638 | 22.300 | 18.612 | 1.198 |

For this pair, using the N-only site profile with `empirical_all` raises
ECN from 0.655 to 1.264. ECS stays at 7.972. The higher expected N count
reduces dNC from 7.723 to 4.004 and ωC from 5.187 to 2.689.

With `each`, the expected synonymous count drops to 0.638. The observed
synonymous overlap is nearly 19 times its expectation, almost as
large a relative excess as for N. This brings ωC close to one.

**Check the effective `asrv` in `csubst_urn_provenance.json`.**
The default urn uses Wallenius sampling, which lets sites have
different weights and samples without replacement. For the usual
codon search with joint endpoint probabilities and default statistics,
`--asrv auto` selects `empirical_all`. Requesting
[count P values](https://github.com/kfuku52/csubst/wiki/Statistical-significance-of-molecular-convergence)
or long-tail calibration switches `auto` to `each`. Asking for P values
can therefore change the estimate itself.

## What simulations tell us

A [simulation study](https://github.com/kfuku52/csubst/blob/29a528e31bacceda8e39605212f33f09aa283e8a/reports/omega_low_count_20261116/EMPIRICAL_URN_ECMK07.md)
used the 71-tip tree from the plant phosphoenolpyruvate carboxylase
(PEPC) example. The study generated nine alignments of 520 codons
under ECMK07, three per condition. Both searches used the same
`ECMK07_GY0K+F` fit for each alignment, with `+R4` for mixed rates.
The PEPC study used the previous N+S site profile for the urn, now
available with `--urn_n_site_rates ns`. The table gives pooled ω<sub>C</sub>
after summing each of the four count columns across pairs and replicates.

| Condition | Generating expectation | Codon model | Urn, `empirical_all`, N+S (`ns`) |
| --- | ---: | ---: | ---: |
| Uniform rates | 1.000 | 0.979 | 0.984 |
| Mixed rates | 1.000 | 1.086 | 1.045 |
| Both branches biased toward preferred amino acids | 3.285 | 3.247 | 3.302 |

For mixed rates, the urn's ECN and ECS are 89.2% and 91.1% of their
generating references. The two errors partly cancel in the pooled ratio,
bringing it close to one. Inspect both counts and individual pairs before
drawing conclusions from a pooled ratio. This comparison covers one
topology and one generating model.

## Reproduce the PGK comparison

Run in an empty directory with CSUBST 1.19.16 and IQ-TREE 3.1.4 on your
path. All four searches share `fit_pgk`. The two `empirical_all` searches
write the default N-only results to `urn` and the N+S results to `urn_ns`.

```bash
csubst dataset --name PGK
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --outdir raw
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --expectation_method urn --asrv empirical_all --outdir urn
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --expectation_method urn --asrv empirical_all \
  --urn_n_site_rates ns --outdir urn_ns
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --expectation_method urn --asrv each --outdir each
```

Check each `csubst_search_run.json` for completion. Match rows by branch
IDs in `csubst_cb_2.tsv`. The following code prints the PGK example.

```python
import pandas as pd

columns = ["OCNany2spe", "OCSany2spe", "ECNany2spe", "ECSany2spe", "omegaCany2spe"]
for folder in ["raw", "urn", "urn_ns", "each"]:
    pairs = pd.read_csv(f"{folder}/csubst_cb_2.tsv", sep="\t")
    pair = pairs.set_index(["branch_id_1", "branch_id_2"]).loc[(23, 51), columns].copy()
    pair["dNC"] = pair["OCNany2spe"] / pair["ECNany2spe"]
    pair["dSC"] = pair["OCSany2spe"] / pair["ECSany2spe"]
    print(folder, pair.round(3).to_dict())
```
