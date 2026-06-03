# Interpreting output files of `csubst search`

This page keeps the historical `...csubst-analyze` URL for compatibility, but
the current primary command is `csubst search` (`csubst analyze` remains a
legacy alias).

By default, `csubst search` writes into `csubst_search/` with prefix `csubst_`.
The most important file for many users is `csubst_cb_K.tsv`, where
`omegaCany2spe` and `OCNany2spe` correspond to the main convergence statistics
discussed in [Fukushima and Pollock (2023)](https://www.nature.com/articles/s41559-022-01932-7).

For a command overview, see:
[csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search)

## Current output layout

Common search outputs:

- `csubst_cb_2.tsv` or `csubst_cb_K.tsv`: main branch-combination tables
- `csubst_cb_stats.tsv`: per-arity summary and search-mode diagnostics
- `csubst_b.tsv`: per-branch substitution summary (`--b yes`, default)
- `csubst_s.tsv`: per-site substitution summary (`--s yes`)
- `csubst_bs.tsv`: branch-site table (`--bs yes`)
- `csubst_cs.tsv`: combinatorial branch-set by site (`--cs yes`)
- `csubst_cbs.tsv`: combinatorial branch-set by site with full combination keys (`--cbs yes`)

Optional auxiliary outputs:

- `csubst_foreground_branch_<TRAIT>.txt`
- `csubst_marginal_branch_<TRAIT>.txt`
- `csubst_epistasis_structure_degree.tsv` when search-time epistasis structure mapping is used
- `csubst_instantaneous_rate_matrix.tsv` when `--write_instantaneous_rate_matrix yes`
- `csubst_nonsyn_recoding.tsv` and `csubst_nonsyn_recoding_pca.png` for recoding workflows

## Search no longer writes inspection artifacts

Tree plots, branch maps, alignment exports, and ancestral-state tree PDFs are no
longer part of `csubst search`. Those outputs now belong to `csubst inspect`.

## Output subset control (`--output_stat`)

`csubst search` can limit which combinatorial statistics are computed and kept:

- default: `--output_stat any2any,any2dif,any2spe`
- full legacy set:
  `--output_stat any2any,any2spe,any2dif,dif2any,dif2spe,dif2dif,spe2any,spe2spe,spe2dif`

Only requested statistics are retained in `csubst_cb_K.tsv` and
`csubst_cb_stats.tsv`. If the default `--cutoff_stat` is incompatible with a
restricted `--output_stat`, CSUBST automatically adjusts the default cutoff to a
compatible statistic.

The current primary selector for the expectation model is `--expectation_method`
(`codon_model` or `urn`). `--omegaC_method` is retained only as a deprecated
alias.

## `csubst_b.tsv`

`csubst_b.tsv` is the per-branch summary table.

Key columns:

- `branch_name`: leaf/internal labels from the input tree
- `branch_id`: stable numeric branch IDs shared across outputs
- `S_sub`, `N_sub`: synonymous and nonsynonymous substitutions on the branch
- `branch_length`: branch length after the tree/alignment load path used by search
- `is_fg`, `is_mg`: foreground and marginal annotations

The figure below is generated from the bundled PGK dataset:

![PGK branch-wise substitutions from csubst_b.tsv](analyze-output-example-pgk-b-scatter.png)

## `csubst_cb_K.tsv`

This is the main convergence table. `K` is the branch-combination arity
specified by `--max_arity`.

Important column groups:

- `branch_id_1`, `branch_id_2`, ...:
  branch IDs participating in each combination
- `dist_bl`, `dist_node_num`:
  inter-branch distances; for K>2 the reported value is the maximum pairwise value
- `branch_num_fg`, `branch_num_mg`, `is_fg`, `is_mf`, `is_mg`:
  foreground/marginal composition of the combination
- `omegaC*`:
  main convergence-rate statistics
- `dNC*`, `dSC*`:
  nonsynonymous and synonymous combinatorial rates
- `OCN*`, `OCS*`:
  observed combinatorial substitution counts/probabilities
- `ECN*`, `ECS*`:
  expected combinatorial substitution counts/probabilities
- `N_sub_k`, `S_sub_k`:
  branch-wise substitution totals for each member branch
- `*_nocalib`:
  pre-calibration dS/omegaC columns when `--calibrate_longtail yes`

Mnemonic:

- `any2spe` is the main convergence statistic
- `any2dif` captures divergence
- `any2any` is the paired-substitution total before splitting into convergence
  vs divergence

## `csubst_cb_stats.tsv`

This file summarizes the search process for each arity.

Useful columns:

- `arity`
- `mode`: `foreground`, `exhaustive`, or `branch_and_bound`
- `cutoff_stat`
- `elapsed_sec`
- `fg_enrichment_factor`
- `dSC_calibration`
- `num_*` and `num_qualified_*` counts
- `median_*` / `total_*` statistics for foreground, marginal, and all groups

Use this file to understand how much the higher-order search was pruned and how
foreground enrichment changed with arity.

## Optional site-axis tables

`csubst_s.tsv`, `csubst_bs.tsv`, `csubst_cs.tsv`, and `csubst_cbs.tsv` are
optional because they can be large.

Current behavior:

- site indices are written on the alignment axis
- when invariant-tip site filtering is active, these tables may include
  `is_site_retained` so you can distinguish filtered vs retained positions

Use these tables when you need site-resolved counts or want to feed branch/site
results into downstream analyses.
