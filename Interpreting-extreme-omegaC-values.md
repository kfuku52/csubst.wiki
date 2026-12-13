# Interpreting extreme ω<sub>C</sub> values

Which PGK branch pair would you inspect first, one with ω<sub>C</sub> above
a million or one with ω<sub>C</sub> near 12? **Start with branches 23 and 51.**
They have support for about five convergent amino acid changes. The pair
with the larger ratio has less than one.

## Read the four counts first

For `any2spe`, changes at the same site reach the same destination from
any starting states. N counts convergent amino acid changes and S counts
synonymous changes to the same codon. Observed counts (OC) sum posterior
support, so they can be fractional. Expected counts (EC) describe the
background under the [chosen expectation model](https://github.com/kfuku52/csubst/wiki/Choosing-an-expectation-model).

| PGK branches | OCN | ECN | OCS | ECS | Raw ω<sub>C</sub> | With α = 0.1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 20, 21 | 0.45559 | 0.000678 | 0.00002557 | 0.04650 | 1,222,819 | 8.083 |
| 23, 51 (foreground) | 5.06198 | 0.35533 | 11.86940 | 10.27890 | 12.337 | 9.830 |

With positive counts, the direct ratio is
`ωC = dNC / dSC = (OCN / ECN) / (OCS / ECS)`.
For 20 and 21, a tiny ECN makes dNC about 672, then dividing by a dSC
of 0.00055 magnifies it again. At four decimal places OCS prints as
`0.0000`. Raising `--float_digit` reveals the small positive value.

## Diagnose a surprising row in `csubst_cb_2.tsv`

| What you see | What to check |
| --- | --- |
| A huge finite `omegaCany2spe` | Read `OCNany2spe` and `ECNany2spe` together. Check whether a small `dSCany2spe` drives the ratio. |
| `Inf` | A positive dNC divided by zero dSC gives infinity. Check for zero or tiny OCS and for a zero expected count in either rate. |
| `NA` | Check for unavailable ECN or ECS. For example, PGK pair 0, 39 includes a branch immediately below the root. CSUBST leaves both expectations unavailable. Keep these rows separate from zero estimates. |

`ocs_status_any2spe` distinguishes `missing`, `zero`, `below_tolerance`,
`below_one` and `at_least_one` before display rounding. With positive
expectations, `count_ratio_omegaCany2spe` uses even tiny positive observed
counts. The unsmoothed `omegaCany2spe` treats observed counts below the
numerical tolerance as zero when forming the rates and sets the ratio to
zero for dNC below tolerance. Extra printed digits do not change these rules.

In this run, 291 of 1,682 rows had ω<sub>C</sub> ≥ 5. Adding OCN ≥ 2
left **nine**. These are the default thresholds for expanding the search
to higher orders. They help prioritize [site inspection](https://github.com/kfuku52/csubst/wiki/Inspecting-spurious-convergence-using-csubst-site).
[Statistical significance](https://github.com/kfuku52/csubst/wiki/Statistical-significance-of-molecular-convergence)
requires a specified null and a set of hypotheses.

## Check sensitivity to pseudocounts

The last column adds 0.1 to **each of the four counts** before forming
the rates. This reverses the ranking of the two pairs. Choose the
smoothing rule before ranking candidates and report the raw counts
alongside any smoothed estimate.

In [60 simulated PGK and 12 simulated PEPC alignments](https://github.com/kfuku52/csubst/blob/29a528e31bacceda8e39605212f33f09aa283e8a/reports/omega_low_count_20261116/OMEGA_REGULARIZATION.md),
the same correction reduced the root mean squared error of `log(1 + ωC)`
against the generating expectation. Among pairs with generating
ω<sub>C</sub> ≥ 1.5, error fell from 1.805 to 0.681 for PGK (672 rows)
and from 1.516 to 0.645 for PEPC (108 rows). The comparison used rows
with finite raw estimates. Smoothing can also bias estimates near one.
These results illustrate sensitivity to α and leave the choice of α open.

## Reproduce the PGK comparison

Start in an empty directory with CSUBST and IQ-TREE on your path.
The example used CSUBST 1.19.10 and IQ-TREE 3.1.4. The first search
fits the current model in `fit_pgk` and the second reuses it.

```bash
csubst dataset --name PGK
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --outdir raw
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --pseudocount_mode symmetric --pseudocount_alpha 0.1 \
  --outdir smooth
```

Check for `"status": "complete"` in each `csubst_search_run.json`.
In `smooth/csubst_cb_2.tsv`, compare `omegaCany2spe_raw` and
`omegaCany2spe_smoothed` for the same branch IDs. To reproduce the
screen on the unsmoothed table, run this in the same directory.

```python
import pandas as pd

pairs = pd.read_csv("raw/csubst_cb_2.tsv", sep="\t")
high = pairs.omegaCany2spe >= 5
print(len(pairs), high.sum(), (high & (pairs.OCNany2spe >= 2)).sum())
```
