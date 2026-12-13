# Statistical significance of molecular convergence

The PGK foreground pair has OCN = 5.062 and ω<sub>C</sub> = 12.337.
It passes the default search thresholds. Yet in **164 of 999** matched
clade draws, the foreground median was at least this large. Deciding
which result to report starts with the question you asked before
examining the data.

| Question | Where to look |
| --- | --- |
| Which branch combinations merit inspection? | The observed counts and [effect sizes](https://github.com/kfuku52/csubst/wiki/Interpreting-extreme-omegaC-values) in `csubst_cb_2.tsv` for pairs. The default expansion thresholds are `OCNany2spe` ≥ 2 and `omegaCany2spe` ≥ 5. |
| Is the median unusually high for my predefined foreground at a given number of branches K? | `--fg_clade_permutation` with the default search strategy. |
| Is an individual pair's ratio unusual under a fitted count model? | Experimental urn count tests with `--calc_omegaC_pvalue yes`. |
| How unusual is the highest qualifying K found across my search? | The [site-indexed maximum-K test](https://github.com/kfuku52/csubst/blob/master/docs/HIGHER_ORDER_SEARCH.md) reports `p_max_k` for one trait and cutoff configuration. |
| Which particular substitutions are enriched in foreground clades? | [`csubst scan`](https://github.com/kfuku52/csubst/wiki/csubst-scan) evaluates recurrent states at individual sites. |

## Example 1. Test a predefined foreground

[Define the foreground](https://github.com/kfuku52/csubst/wiki/Foreground-specification) independently of the
molecular results. With the default expansion strategy, CSUBST draws
foreground clades that preserve the number of stems in each clade-size
bin. At each K, it compares the observed median `omegaCany2spe` to
medians from valid draws. The molecular fit stays fixed.

Start in an empty directory with IQ-TREE on your path. Both examples
used CSUBST 1.19.10 and IQ-TREE 3.1.4.

```bash
csubst dataset --name PGK
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --fg_clade_permutation 999 --outdir clade
```

The PGK foreground contains one eligible pair (23, 51), so the K = 2
median is that pair's ratio. The median of the 999 null medians was
0.662. The upper-tail fraction was **164/999 = 0.164**. Check the
reported numerator and denominator in `clade/csubst.log` and the
`median_omegaCany2spe_fg` column of `clade/csubst_cb_stats.tsv`.
A large median alone can be misleading when the null has a long upper tail.

This fraction applies to the clade-size matching scheme at K = 2.
Adding `--fg_trait_tree` selects a different
[trait evolution model](https://github.com/kfuku52/csubst/blob/master/docs/HIGHER_ORDER_SEARCH.md#foreground-clade-permutations)
with its own sampling assumptions and plus-one correction.

## Example 2. Test a pair under a count model

Run this in the same directory to reuse the IQ-TREE fit. This example
changes the [expectation model](https://github.com/kfuku52/csubst/wiki/Choosing-an-expectation-model)
to `urn --asrv each` because count P values require a compatible urn
configuration. The ordinary codon-model estimate has no such count test.

```bash
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --expectation_method urn --asrv each \
  --output_stat any2spe --calc_omegaC_pvalue yes \
  --omegaC_pvalue_null_model poisson --omegaC_pvalue_niter_schedule 9999 \
  --outdir test
```

Read the row for branches 23 and 51 in `test/csubst_cb_2.tsv`.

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

## Account for how many results you searched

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
No triplets were generated. The results illustrate how selection changes
the question. They leave the error rate for today's joint estimator and
the power to detect true convergence open.

Report the trait definition, K, cutoffs, expectation and null model,
number of valid draws and set of tests adjusted together. Separate Q
values at each K leave searches across genes, traits, arities and
alternative thresholds to be accounted for in the study design.
