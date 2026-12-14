# Statistical significance of molecular convergence

Suppose two lineages independently evolved the same trait. You can use
[`csubst search`](https://github.com/kfuku52/csubst/wiki/csubst-search) to ask whether their proteins
also acquired the same amino acids at the same sites. To assess how
surprising that pattern is, you need to specify which branches you
chose and what you would expect to see by chance.

A **foreground** is the set of branches you want to study, for example
the branches where the trait arose. A foreground chosen before looking
at the sequences poses a different statistical question from a pair
chosen because it ranked first in a search of the entire tree.

## What the search thresholds mean

K is the number of branches in a comparison. For a pair (K = 2),
`OCNany2spe` estimates how many sites show convergence to the same
amino acid. It sums support across sites, so it can be fractional.
The ratio
[ω<sub>C</sub>](https://github.com/kfuku52/csubst/wiki/Interpreting-extreme-omegaC-values) compares that
count with its expectation, using synonymous convergence as a reference.
By default, CSUBST uses OCN ≥ 2 and ω<sub>C</sub> ≥ 5 to decide which
combinations to extend to larger sets of branches.

These thresholds describe the size of an effect. A **P value** measures
how often a specified null model produces a statistic at least as extreme
as the one observed. The appropriate null depends on the question.

| Question | Where to look |
| --- | --- |
| Which branch combinations merit inspection? | Compare observed and expected counts alongside ω<sub>C</sub> in `csubst_cb_2.tsv` for pairs. |
| Is the median ω<sub>C</sub> unusually high for a predefined foreground at a given K? | `--fg_clade_permutation` with the default search strategy. |
| Is an individual pair's ratio unusual under a fitted count model? | Experimental urn count tests with `--calc_omegaC_pvalue yes`. |
| How unusual is the highest qualifying K found across my search? | The [site-indexed maximum-K test](https://github.com/kfuku52/csubst/blob/master/docs/HIGHER_ORDER_SEARCH.md) reports `p_max_k` for one trait and cutoff configuration. |
| Which particular substitutions are enriched in foreground clades? | [`csubst scan`](https://github.com/kfuku52/csubst/wiki/csubst-scan) evaluates recurrent states at individual sites. |

## Example 1. Compare a predefined foreground with other clades

The [phosphoglycerate kinase (PGK) dataset](https://github.com/kfuku52/csubst/wiki/csubst-dataset)
contains a rooted gene tree and 33 vertebrate sequences aligned over
417 codons. Its [foreground file](https://github.com/kfuku52/csubst/wiki/Foreground-specification)
selects the branch leading to one opossum gene copy (23) and the
branch leading to the common ancestor of eight placental mammal
sequences (51). Here the question is whether these branches show
unusually high convergence compared with other branches on this tree.

For each permutation, CSUBST selects a new foreground, matching the
number of branches entering clades in each clade-size range. It keeps
the molecular fit fixed and calculates the median ω<sub>C</sub> among
eligible foreground combinations at each K. With only two foreground
branches, the observed median at K = 2 is simply the value for that pair.

Start in an empty directory with IQ-TREE on your path. Both examples
used CSUBST 1.19.10 and IQ-TREE 3.1.4.

```bash
csubst dataset --name PGK
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --fg_clade_permutation 999 --outdir clade
```

Branches 23 and 51 have **OCN = 5.062 and ω<sub>C</sub> = 12.337**.
They pass both search thresholds. The median of the simulated foreground
medians was 0.662, but 164 of 999 draws reached or exceeded 12.337.
The resulting upper-tail fraction, **164/999 = 0.164**, exceeds 0.05.
Under this test, the foreground median is not significant at the 5% level.

Check the numerator and denominator in `clade/csubst.log` and the
`median_omegaCany2spe_fg` column of `clade/csubst_cb_stats.tsv`.

This fraction applies to the clade-size matching scheme at K = 2.
Adding `--fg_trait_tree` selects a different
[trait evolution model](https://github.com/kfuku52/csubst/blob/master/docs/HIGHER_ORDER_SEARCH.md#foreground-clade-permutations)
with its own sampling assumptions and plus-one correction.

## Example 2. Test a pair under a count model

Here the branches stay fixed. The test simulates convergence counts
for this pair under a fitted background, then compares the observed
ratio with the simulated ratios. CSUBST supports this test with a
compatible [urn expectation](https://github.com/kfuku52/csubst/wiki/Choosing-an-expectation-model).
In this example, `--asrv each` fixes how much change led to each
destination on each branch and estimates where those changes might
coincide.

Run the command in the same directory to reuse the IQ-TREE fit. The
switch from the codon model to the urn changes the expected counts
and thus the value of ω<sub>C</sub> being tested.

```bash
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --expectation_method urn --asrv each \
  --output_stat any2spe --calc_omegaC_pvalue yes \
  --omegaC_pvalue_null_model poisson --omegaC_pvalue_niter_schedule 9999 \
  --outdir test
```

Read the row for branches 23 and 51 in `test/csubst_cb_2.tsv`. The
table includes both a P value for the pair and a Q value adjusted for
the multiple pairs tested together.

| Column | Value | Meaning |
| --- | ---: | --- |
| `omegaCany2spe` | 1.198 | The effect size under this urn expectation |
| `pvalue_n_any2spe` | 9,999 | Valid Poisson draws, with zero undefined draws for this pair |
| `pomegaCany2spe` | 0.1978 | Upper-tail P for **1.198** under the fitted count null |
| `qomegaCany2spe` | 0.2139 | Benjamini–Hochberg adjustment across 1,620 available pair P values for this statistic |

The count test uses `(r + 1) / (B + 1)` for r draws at least as extreme
as the observation among B valid draws. Check `pvalue_undefined_any2spe`
as well. This procedure conditions on fitted counts. It leaves the
alignment, ancestral reconstruction and candidate selection fixed.
**Attaching P = 0.1978 to the codon-model ratio of 12.337 would mix two
different analyses.** See [count-test assumptions](https://github.com/kfuku52/csubst/blob/master/docs/PSEUDOCOUNT_PVALUES.md).

To verify both examples, count the valid clade medians at least as high
as the observation, then look up the individual pair in the urn run.

```python
import pandas as pd

stats = pd.read_csv("clade/csubst_cb_stats.tsv", sep="\t")
medians = stats.set_index("mode")["median_omegaCany2spe_fg"]
draws = medians[medians.index.str.startswith("randomization_")].dropna()
print((draws >= medians.at["exhaustive"]).sum(), len(draws))

pairs = pd.read_csv("test/csubst_cb_2.tsv", sep="\t")
print(pairs.pomegaCany2spe.count())
columns = ["omegaCany2spe", "pomegaCany2spe", "qomegaCany2spe"]
print(pairs.set_index(["branch_id_1", "branch_id_2"]).loc[(23, 51), columns])
```

## How selecting a pair affects the result

In a [historical null simulation](https://github.com/kfuku52/csubst/blob/29a528e31bacceda8e39605212f33f09aa283e8a/reports/issue46_pipeline_20260910/README.md),
each of 200 independent alignments had eight tips, 400 codons and no
imposed convergence. Each search evaluated 52 branch pairs.

| Reporting rule | Searches with a result |
| --- | ---: |
| P ≤ 0.05 for one prespecified pair | 2/200 (1%) |
| P ≤ 0.05 for any pair passing both effect-size cutoffs | 26/200 (13%) |
| Q ≤ 0.05 for any pair passing both cutoffs | 0/200 |

These are the long-tree `hypergeom_pp005` runs with CSUBST 1.15.2,
marginal ancestral probabilities, `--asrv each` and `--min_sub_pp 0.05`.
No triplets were generated. The jump from 1% to 13% illustrates the
consequences of selecting a pair after examining many results. These
simulations did not evaluate the current joint estimator or the power
to detect true convergence.

CSUBST applies the multiple-testing adjustment separately for each
statistic and each K. When reporting results, describe the foreground,
the cutoffs, the expectation model, the null distribution, the number
of valid draws and which tests were adjusted together. If you also
searched across genes, traits, values of K or cutoffs, explain how
you accounted for those additional comparisons.
