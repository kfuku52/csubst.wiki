# Choosing a codon model

On the bundled PGK alignment, both the previous and current defaults give
about **five convergent amino acid changes** for branches 23 and 51.
Their estimated ω<sub>C</sub> changes from **1.93 to 12.34** because the
two models predict very different background counts.

Starting with [CSUBST 1.18.0](https://github.com/kfuku52/csubst/blob/v1.18.0/csubst/cli.py#L1439-L1471),
[`csubst search`](https://github.com/kfuku52/csubst/wiki/csubst-search)
(including `analyze`) and [`csubst benchmark`](https://github.com/kfuku52/csubst/wiki/csubst-benchmark)
use **`ECMK07_GY0K+F+R4`** for new IQ-TREE fits. Start with this model for
a new analysis. For comparisons with earlier results, select the original
model explicitly, for example `--iqtree_model ECMK07+F+R4`.

## What GY0K adds

[ECMK07](https://pubmed.ncbi.nlm.nih.gov/17400572/) describes how readily
each pair of codons interchanges, including pairs that differ at two or
three nucleotide positions. The balance of nonsynonymous (N) and synonymous
(S) changes in this empirical matrix may differ from that of the gene you
are studying.

The `_GY0K` suffix keeps ECMK07's pattern of exchangeabilities and adds **one
multiplier for all nonsynonymous codon pairs**. IQ-TREE estimates it from
the entire alignment, keeping the supplied tree topology fixed. A multiplier of 1
recovers the original matrix. A value below 1 reduces the relative rate
of N changes compared with S changes. GY0K adds no separate
transition/transversion parameter.

Both models use codon frequencies counted from the alignment (`+F`) and
four fitted FreeRate categories (`+R4`). IQ-TREE re-estimates branch
lengths, category rates and weights for each fit. See the
[IQ-TREE codon models](https://iqtree.github.io/doc/Substitution-Models#codon-models).

## Reading the PGK result

For `any2spe`, the two branches change to the same amino acid (N) or
undergo synonymous changes to the same codon (S) at a site. Their ancestral
states may differ. CSUBST infers the observed counts from
[branch endpoint probabilities](https://github.com/kfuku52/csubst/wiki/Joint-endpoint-posteriors),
so fractional counts are normal. With the default
`--expectation_method codon_model`, the fitted model also predicts the
expected counts. Changing the model can therefore change all four counts.
To keep the IQ-TREE fit fixed and vary how CSUBST predicts the background,
see [Choosing an expectation model](https://github.com/kfuku52/csubst/wiki/Choosing-an-expectation-model).

| Measure for branches 23 and 51 | `ECMK07+F+R4` | `ECMK07_GY0K+F+R4` |
| --- | ---: | ---: |
| Observed N (`OCNany2spe`) | 5.0720 | 5.0620 |
| Expected N (`ECNany2spe`) | 1.0225 | 0.3553 |
| Observed S (`OCSany2spe`) | 10.8613 | 11.8694 |
| Expected S (`ECSany2spe`) | 4.2164 | 10.2789 |
| `dNCany2spe` = OCN / ECN | 4.9605 | 14.2459 |
| `dSCany2spe` = OCS / ECS | 2.5759 | 1.1547 |
| **`omegaCany2spe` = dNC / dSC** | **1.9257** | **12.3370** |

Here the hybrid predicts fewer matching N changes, so dNC rises. It also
predicts more matching S changes, so dSC falls. Both effects raise
ω<sub>C</sub>. The direction and size of the change depend on the alignment
and branch pair. A larger ratio alone does not establish stronger evidence
for adaptive convergence.

The fitted N multiplier was **0.278** for the whole alignment
(`codon.parameter_source.omega` in `csubst_endpoint_model.json`).
IQ-TREE's `omega_E` of **0.0514** is a
derived ratio based on the model's stationary N and S substitution rates.
Only [ω<sub>C</sub>](https://github.com/kfuku52/csubst/wiki/How-%CF%89-and-%CF%89_C-are-different)
describes convergence on this particular pair of branches.

## Why the default changed

Simulations let us check whether the fitted model recovers the expected
counts when the underlying process is known. In six simulations on the
PEPC tree with variable site rates and no directional bias, the generating
process predicts a pooled ω<sub>C</sub> of **1**. The table compares the
same 50,262 branch-pair observations across the six replicates. Each
expected-count column is divided by its known background value, so **1**
means agreement. We summed each count before computing the pooled ratio.
All four models used the same tree topology and four FreeRate categories.

| Fitted model | ECN / reference | ECS / reference | Pooled ω<sub>C</sub> |
| --- | ---: | ---: | ---: |
| `ECMK07+F+R4` | 3.487 | 0.466 | 0.152 |
| `ECMK07_GY0K+F+R4` | 1.002 | 0.959 | 1.013 |
| `GY+F+R4` | 2.537 | 1.212 | 0.489 |
| `MGK+F3X4+R4` | 2.017 | 1.046 | 0.549 |

Fixed ECMK07 overpredicted N and underpredicted S, pushing the pooled
ratio below 1. Fitting the multiplier brought both expectations close
to their reference values. This improvement in the background estimates
motivated the change in default.

The simulator used an ECMK07 matrix with rescaled N rates, so these
conditions favor the hybrid. Other models had smaller errors for some
measures, including the root mean squared error of individual pairs'
`log(1 + omegaC)`. The comparison with MGK also changes how frequencies
are estimated (`+F3X4` uses nucleotide frequencies at each codon position).
See the [four-model comparison](https://github.com/kfuku52/csubst/blob/master/reports/omega_low_count_20261116/CODON_MODEL_COMPARISON.md)
for the other simulation conditions and [per-replicate counts](https://github.com/kfuku52/csubst/blob/master/reports/omega_low_count_20261116/codon_model_comparison_summary.tsv).

## Compare models on the same data

Run these commands in an empty directory with IQ-TREE on your path.
Separate `--iqtree_outdir` values keep both fits, and separate `--outdir`
values keep both sets of CSUBST tables. This example refits both models
even though the PGK dataset includes an older fit.

```bash
csubst dataset --name PGK
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07+F+R4 --iqtree_outdir fit_fixed --outdir search_fixed
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_hybrid --outdir search_hybrid
```

Check that `csubst_search_run.json` says `complete` in each output
directory. Compare the row with `branch_id_1 = 23` and `branch_id_2 = 51`
in the two `csubst_cb_2.tsv` files. The PGK example uses CSUBST 1.19.10
and IQ-TREE 3.1.4 on macOS arm64. Values can vary with the fit.

For a sensitivity analysis, try `GY+F+R4` to see whether a conclusion
holds under a mechanistic model that allows only single-nucleotide
changes in one step. Keep the topology, foreground labels, posterior
settings and expectation method the same. Match rows by branch IDs.
Check the four counts and `ocs_status_any2spe` before interpreting the
ratio, especially when observed synonymous counts are small.
See [Interpreting search output](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-analyze).

## Reusing a fit

- To reuse the bundled PGK or PEPC fit, select `--iqtree_model ECMK07+F+R4`
  and keep the dataset's IQ-TREE directory.
- To use a new default search fit in `csubst sites`, specify
  `--iqtree_model ECMK07_GY0K+F+R4` and the same `--iqtree_outdir`.
  Keep the matching `.ckp.gz` and verbose `.log`. CSUBST reads the
  multiplier from the checkpoint.
- When you explicitly supply all five IQ-TREE files (`.iqtree`, `.log`,
  `.rate`, `.state`, `.treefile`), their fitted model takes precedence.
  Use `--iqtree_redo yes` to request a fresh fit. See
  [IQ-TREE input and reuse rules](https://github.com/kfuku52/csubst/blob/master/docs/CLI_SAFETY.md).
