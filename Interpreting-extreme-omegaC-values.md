# Interpreting extreme ω<sub>C</sub> values

When two branches of a gene tree independently acquire the same amino
acid at the same aligned site, they show **amino acid convergence**.
[`csubst search`](https://github.com/kfuku52/csubst/wiki/csubst-search) estimates how often this happened
across a coding sequence. It also reports ω<sub>C</sub>, a ratio that
compares the amount of convergence with a background expectation.

A large ratio can arise even when the evidence for a shared change is
weak. To see why, start with the counts that go into the ratio.

## How to read a branch pair

Each row of `csubst_cb_2.tsv` describes two branches. The columns ending
in `any2spe` count changes to the same destination, regardless of the
starting states. CSUBST compares two kinds of changes at matching sites.

| Changes on both branches | Observed count | Expected count |
| --- | --- | --- |
| Nonsynonymous changes to the same amino acid | `OCNany2spe` | `ECNany2spe` |
| Synonymous changes to the same codon, preserving the amino acid | `OCSany2spe` | `ECSany2spe` |

The observed counts sum the [posterior support for changes](https://github.com/kfuku52/csubst/wiki/Joint-endpoint-posteriors)
over sites. Uncertain ancestral states can give a site partial support,
so these counts can be fractional. The expected counts come from the
[chosen background model](https://github.com/kfuku52/csubst/wiki/Choosing-an-expectation-model).

For positive counts, divide each observed count by its expectation.
The resulting rates are `dNC = OCN / ECN` and `dSC = OCS / ECS`.
Their ratio, **ω<sub>C</sub> = dNC / dSC**, can be large because dNC is
large, dSC is small, or both.

## Two pairs in the same gene tree

The [phosphoglycerate kinase (PGK) example](https://github.com/kfuku52/csubst/wiki/csubst-dataset)
contains 33 vertebrate gene sequences aligned over 417 codons and a
rooted gene tree. The supplied `foreground.txt` specifies two branches
of interest before the search. Branch 23 leads to one opossum gene
copy. Branch 51 leads to the common ancestor of eight placental mammal
sequences. The branch IDs refer to this particular tree.

The same search also evaluates branches 20 and 21, which lead to two
other opossum gene copies. The table compares both pairs using the
current default [codon model](https://github.com/kfuku52/csubst/wiki/Choosing-a-codon-model).
The last column shows how sensitive each ratio is to adding a small
pseudocount (α = 0.1) to all four counts.

| PGK branches | OCN | ECN | OCS | ECS | Raw ω<sub>C</sub> | With α = 0.1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 20, 21 | 0.45559 | 0.000678 | 0.00002557 | 0.04650 | 1,222,819 | 8.083 |
| 23, 51 (foreground) | 5.06198 | 0.35533 | 11.86940 | 10.27890 | 12.337 | 9.830 |

For branches **20 and 21**, the estimated count of convergent amino
acid changes is only 0.456. The model predicts even fewer (0.000678),
so dNC is about 672. Dividing by a dSC of just 0.00055 raises the
ratio above a million. At four decimal places OCS rounds to `0.0000`.
Use `--float_digit 12` to see the small positive value.

For branches **23 and 51**, the data support about five convergent
amino acid changes. The synonymous count is close to its expectation,
so dSC is about 1.15. This pair has more support for shared changes
despite its much smaller ratio. To identify the sites contributing
that support, inspect these branch IDs with [`csubst sites`](https://github.com/kfuku52/csubst/wiki/csubst-sites).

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

A pseudocount is a small value added before division to limit the
influence of sparse counts. Adding α = 0.1 to OCN, ECN, OCS and ECS
reverses the ranking of the two PGK pairs. Choose the
smoothing rule before ranking candidates and report the raw counts
alongside any smoothed estimate.

A [simulation study on the PGK and phosphoenolpyruvate carboxylase (PEPC) trees](https://github.com/kfuku52/csubst/blob/29a528e31bacceda8e39605212f33f09aa283e8a/reports/omega_low_count_20261116/OMEGA_REGULARIZATION.md)
compared estimates with the known values used to generate 60 PGK
and 12 PEPC alignments. For branch pairs whose expected ω<sub>C</sub>
was at least 1.5, the correction reduced the root mean squared error
of `log(1 + ωC)` from 1.805 to 0.681 in PGK (672 pairs) and from
1.516 to 0.645 in PEPC (108 pairs). The comparison included only
finite raw estimates. The same correction biased some estimates
upward when the expected ratio was near one.

## Reproduce the PGK comparison

Start in an empty directory with CSUBST and IQ-TREE on your path.
The example used CSUBST 1.19.10 and IQ-TREE 3.1.4. Both searches use
the same fitted codon model and report 12 decimal places so small
counts remain visible. Only the second search applies pseudocounts.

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
