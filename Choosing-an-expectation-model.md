# Choosing an expectation model

Start with `--expectation_method codon_model`, the default for
[`csubst search`](https://github.com/kfuku52/csubst/wiki/csubst-search). Try the experimental `urn`
if you want to ask how often substitutions would coincide **given the
amount of change observed on each branch**. Choose the background that
matches your question before looking at the largest ratios.

Two choices affect this comparison. [`--iqtree_model`](https://github.com/kfuku52/csubst/wiki/Choosing-a-codon-model)
determines the codon model used to infer substitutions in both approaches.
`--expectation_method` determines the expected nonsynonymous and synonymous
counts (ECN and ECS) used to normalize the observed counts (OCN and OCS).

## What does each calculation hold fixed?

| Setting | How it predicts overlap at the same sites |
| --- | --- |
| `codon_model` | Uses the fitted substitution matrix Q, branch lengths, inferred parental states and site-rate probabilities to predict changes along each branch. |
| `urn --asrv empirical_all` | Keeps each branch's observed N and S totals separately. Allocates those totals to destinations and sites using opportunities learned across eligible branches. |
| `urn --asrv each` | For `any2spe`, keeps each branch's observed totals by destination and estimates destination-specific site weights. This conditions on which states the branches reached as well as how much they changed. |

The [codon calculation](https://github.com/kfuku52/csubst/wiki/Joint-endpoint-posteriors) averages
predictions over uncertainty in ancestral states and rates. An urn
represents eligible sites as items with different probabilities of
being chosen. For each destination, CSUBST estimates how often all
branches would choose the same sites. The counts can be fractional
because they come from posterior probabilities.

With `empirical_all`, the focal branches contribute to learning the
background even when you supply a foreground file. A pattern concentrated
on those branches can therefore raise its own expectation. For pairs,
`--asrv empirical` offers a four-fold comparison that excludes both
branches' folds from training. It also changes how N and S totals are
assigned. See [urn assumptions and calibration](https://github.com/kfuku52/csubst/blob/master/docs/URN_CALIBRATION.md).

## One PGK pair, three backgrounds

For branches 23 and 51, all three searches find **OCN = 5.062 and
OCS = 11.869** for `any2spe`. They reuse a single `ECMK07_GY0K+F+R4`
fit and the same joint endpoint probabilities.

| Expectation | ECN | ECS | dNC = OCN/ECN | dSC = OCS/ECS | ω<sub>C</sub> = dNC/dSC |
| --- | ---: | ---: | ---: | ---: | ---: |
| Codon model | 0.355 | 10.279 | 14.246 | 1.155 | 12.337 |
| Urn, `empirical_all` | 0.655 | 7.972 | 7.723 | 1.489 | 5.187 |
| Urn, `each` | 0.227 | 0.638 | 22.300 | 18.612 | 1.198 |

With `each`, the expected synonymous count drops to 0.638. The observed
synonymous overlap is now nearly 19 times its expectation, almost as
large a relative excess as for N. The ratio moves close to one even
though the evidence for the observed amino acid changes is unchanged.

**Check the effective `asrv` in `csubst_urn_provenance.json`.**
For ordinary joint codon searches with the Wallenius urn and default
statistics, `--asrv auto` selects `empirical_all`. Requesting
[count P values](https://github.com/kfuku52/csubst/wiki/Statistical-significance-of-molecular-convergence)
or long-tail calibration switches `auto` to `each`. Asking for P values
can therefore change the estimate itself.

## What simulations tell us

[Nine PEPC simulations](https://github.com/kfuku52/csubst/blob/29a528e31bacceda8e39605212f33f09aa283e8a/reports/omega_low_count_20261116/EMPIRICAL_URN_ECMK07.md)
used 71 tips, 520 codons and three replicates per condition. The generator
used ECMK07. Both searches used the same `ECMK07_GY0K+F` fit for each
alignment, with `+R4` for mixed rates. The table gives pooled ω<sub>C</sub>
after summing each of the four count columns across pairs and replicates.

| Condition | Generating expectation | Codon model | Urn, `empirical_all` |
| --- | ---: | ---: | ---: |
| Uniform rates | 1.000 | 0.979 | 0.984 |
| Mixed rates | 1.000 | 1.086 | 1.045 |
| Both branches biased toward preferred amino acids | 3.285 | 3.247 | 3.302 |

The mixed-rate urn estimate is close to one even though ECN and ECS
are only 89.2% and 91.1% of their generating references. The two errors
partly cancel. Inspect both counts and individual pairs before drawing
conclusions from a pooled ratio. This comparison covers one topology
and one generating model.

## Reproduce the PGK comparison

Run in an empty directory with IQ-TREE on your path. The example used
CSUBST 1.19.10 and IQ-TREE 3.1.4. All searches share `fit_pgk`.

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
  --float_digit 12 --expectation_method urn --asrv each --outdir each
```

Check each `csubst_search_run.json` for completion. Match rows by branch
IDs in `csubst_cb_2.tsv`. The following code prints the PGK example.

```python
import pandas as pd

columns = ["OCNany2spe", "OCSany2spe", "ECNany2spe", "ECSany2spe", "omegaCany2spe"]
for folder in ["raw", "urn", "each"]:
    pairs = pd.read_csv(f"{folder}/csubst_cb_2.tsv", sep="\t")
    pair = pairs.set_index(["branch_id_1", "branch_id_2"]).loc[(23, 51), columns]
    print(folder, pair.round(4).to_dict())
```
