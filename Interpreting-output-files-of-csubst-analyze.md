# Interpreting output files of `csubst search`

After [`csubst search`](https://github.com/kfuku52/csubst/wiki/csubst-search), start with
`csubst_search/csubst_cb_2.tsv`. Each row represents a pair of
branches from the rooted gene tree. Use `branch_id_1` and
`branch_id_2` to look up the branches in `csubst_b.tsv`.

Two columns summarize convergence to the same amino acid at the
same site. `OCNany2spe` estimates how many such changes the pair
shares. `omegaCany2spe` compares their observed and expected counts
relative to synonymous convergence. These are the main statistics in
[Fukushima and Pollock (2023)](https://www.nature.com/articles/s41559-022-01932-7).

When ranking rows, [inspect extreme ωC values](https://github.com/kfuku52/csubst/wiki/Interpreting-extreme-omegaC-values)
alongside the four count columns. For `pomegaCany2spe`, `qomegaCany2spe` and
foreground permutation results, see
[Statistical significance of molecular convergence](https://github.com/kfuku52/csubst/wiki/Statistical-significance-of-molecular-convergence).

Current analyses default to joint endpoint posteriors, whereas the legacy
marginal estimator can give different counts and rankings. See
[joint endpoint posteriors](https://github.com/kfuku52/csubst/blob/master/docs/ENDPOINT_POSTERIORS.md)
for estimator definitions and observation eligibility, including `NA` values
and `S_eligible_count` / `N_eligible_count`. Do not interpret an unavailable
observation as an observed zero.

For K branches, the corresponding file is `csubst_cb_K.tsv`. The
examples use the default output directory `csubst_search/` and prefix
`csubst`. Older workflows may call the same command `csubst analyze`.

## Current output layout

Common search outputs:

- `csubst_cb_2.tsv` or `csubst_cb_K.tsv`: main branch-combination tables
- `csubst_cb_stats.tsv`: per-arity summary and search-mode diagnostics
- `csubst_b.tsv`: per-branch substitution summary (`--b yes`, default)
- `csubst_s.tsv`: per-site substitution summary (`--s yes`)
- `csubst_bs.tsv`: branch-site table (`--bs yes`)
- `csubst_cs.tsv`: per-site combinatorial counts summed over the examined branch combinations (`--cs yes`)
- `csubst_cbs.tsv`: one row per branch combination and site, with the combination's branch IDs (`--cbs yes`)

Optional auxiliary outputs:

- `csubst_foreground_branch_<TRAIT>.txt`
- `csubst_marginal_branch_<TRAIT>.txt`
- `csubst_epistasis_structure_degree.tsv` when search-time epistasis structure mapping is used
- `csubst_instantaneous_rate_matrix.tsv` when `--write_instantaneous_rate_matrix yes`
- `csubst_nonsyn_recoding.tsv` for amino-acid grouping recodings

## Search no longer writes inspection artifacts

Tree plots, branch maps, alignment exports, and ancestral-state tree PDFs are no
longer part of `csubst search`. Those outputs now belong to `csubst inspect`.
The optional `csubst_nonsyn_recoding_pca.png` is also an `inspect` output;
see [Recoding PCA](https://github.com/kfuku52/csubst/wiki/Recoding-PCA).

## Output subset control (`--output_stat`)

`csubst search` can limit which combinatorial statistics are computed and kept:

- default: `--output_stat any2any,any2dif,any2spe`
- full legacy set:
  `--output_stat any2any,any2spe,any2dif,dif2any,dif2spe,dif2dif,spe2any,spe2spe,spe2dif`

Only requested statistics are retained in `csubst_cb_K.tsv` and
`csubst_cb_stats.tsv`. If the default `--cutoff_stat` is incompatible with a
restricted `--output_stat`, CSUBST automatically adjusts the default cutoff to a
compatible statistic.

The expectation model is selected with `--expectation_method` (`codon_model` or
`urn`). The former `--omegaC_method` option has been removed.

## `csubst_b.tsv`

`csubst_b.tsv` is the per-branch summary table.

Key columns:

- `branch_name`: leaf/internal labels from the input tree
- `branch_id`: stable numeric branch IDs shared across outputs
- `S_sub`, `N_sub`: synonymous and nonsynonymous substitutions on the branch
- `branch_length`: branch length after the tree/alignment load path used by search
- `is_fg`, `is_mg`: foreground and marginal annotations

With named traits, foreground/marginal columns carry the trait suffix, such as
`is_fg_C4`. The same suffix convention applies to trait-specific columns in
the branch-combination and summary tables.

The figure shows branch-level counts for the 33-sequence
[phosphoglycerate kinase (PGK) dataset](https://github.com/kfuku52/csubst/wiki/csubst-dataset).

![PGK branch-wise substitutions from csubst_b.tsv](analyze-output-example-pgk-b-scatter.png)

## `csubst_cb_K.tsv`

This is the main convergence table. `K` is the branch-combination arity of that
file; `--max_arity` is the search's upper limit.

Important column groups:

- `branch_id_1`, `branch_id_2`, ...:
  branch IDs participating in each combination
- `dist_bl` and its alias `dist_parent_bl` give the patristic distance between
  branch parents. Sister branches have distance zero. For K>2 the table gives
  the largest pairwise value, in units of the analysis tree's branch lengths.
- `dist_bl_legacy` reproduces the historical `dist_bl` column. It uses the
  child-node path minus the length of the second branch, then takes the
  maximum at K>2. Use it when reproducing historical distance-based selection
  or plots. [Definitions and literature](https://github.com/kfuku52/csubst/blob/master/docs/HIGHER_ORDER_SEARCH.md#measuring-distance-between-branches)
- `count_ratio_omegaC*` uses the direct four-count ratio, including tiny positive
  counts. `ocs_status_*` reports `missing`, `zero`, `below_tolerance`, `below_one`
  or `at_least_one` for the matching observed synonymous mass.
- `dist_node_num` gives the topological distance, taking the maximum at K>2.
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

When `--min_ocn_site_pp` is positive, the summary records that probability
threshold. The corresponding cb table reports a `cutoff_OCN<stat>` column
for each OCN cutoff. It sums qualifying site-level probabilities across the
branch combination and supplies the OCN value for the qualified-row counts.

Useful columns:

- `arity`
- `mode`: `foreground`, `exhaustive`, or `branch_and_bound`
- `cutoff_stat`
- `high_order_pruning` gives the effective method at each heuristic arity.
- `expansion_eligible` counts eligible K−1 subsets before the cap.
- `expansion_cap_dropped` counts eligible subsets discarded by `--max_combination`.
- `num_generated` counts independent K combinations generated from the retained subsets.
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

The row keys are:

| Table | Row keys | Meaning |
| --- | --- | --- |
| `s` | `site` | Single-substitution totals at each site |
| `bs` | `branch_id`, `site` | Single-substitution totals for one branch and site |
| `cs` | `site` | Combinatorial counts summed over the combinations examined at that arity |
| `cbs` | `branch_id_1`, ..., `branch_id_K`, `site` | Combinatorial counts for one branch combination and site |

`cs` does not retain branch IDs. Use `cbs` when you need to compare individual
branch combinations. With the default four output decimal places, aggregating
saved `cbs` rows can differ slightly from saved `cs` values because each row is
rounded separately. Use a larger `--float_digit` if that precision matters.

Coordinates and filtering:

- `site` is **0-based** on the original codon alignment, not the internal
  filtered site axis
- sites/scan use the **1-based** column `codon_site_alignment`; for the same
  input alignment, convert `site + 1` before joining against that column
- when invariant-tip site filtering is active, these tables may include
  `is_site_retained` so you can distinguish filtered vs retained positions

Use these tables when you need site-resolved counts or want to feed branch/site
results into downstream analyses.
