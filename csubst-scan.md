# csubst scan

Use `csubst scan` to identify specific amino acid changes that recur
in lineages of interest. For example, several lineages may have
independently acquired serine at alignment position 778. A scan reports
which lineages support that change and tests whether it occurs more
frequently there than on control branches.

Start with a codon alignment, a rooted gene tree and a
[foreground file](https://github.com/kfuku52/csubst/wiki/Foreground-specification) naming the lineages
of interest. Each candidate refers to a site and a target state. To
summarize convergence across all sites for a particular combination
of branches, use [`csubst search`](https://github.com/kfuku52/csubst/wiki/csubst-search).

## Minimal command

```bash
csubst scan \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt
```

The default scan writes outputs under `csubst_scan/`, uses `--scan_unit_mode
clade` and `--scan_match any2spe`, tests foreground branches against all
non-foreground branches, and calibrates rate-enrichment P values with full
foreground-clade permutations.

For the default method of estimating substitution support since version
1.16.0, see [joint endpoint probabilities](https://github.com/kfuku52/csubst/wiki/Joint-endpoint-posteriors).

## When to use it

Use `csubst scan` when you want to:

- find recurrent substitutions shared by foreground clades without enumerating
  foreground branch combinations
- detect partial foreground sharing, such as a substitution present in 8 of 10
  foreground units
- compare foreground event counts and branch-length exposure with non-foreground
  or sister branches
- prioritize candidates by site rate, rate quantile, amino-acid conservation,
  state conservation, and rate-enrichment P values
- generate a quick tree + detected-site summary plot for top scan hits

Run `csubst doctor` first when working with a new dataset.

For fitted bootstrap calibration, `--scan_bootstrap_workers 2 --threads 4`
runs two independent IQ-TREE refits concurrently with two threads each.
The default is one worker. Each replicate keeps its own seed and directory.

## Foreground units

`--scan_unit_mode` defines independent foreground support units:

- `clade` (default): automatically split disconnected foreground regions and
  scan all branches within each foreground clade
- `stem`: use the same automatic split but scan only the stem branch of each
  foreground clade
- `lineage`: treat each nonzero lineage ID in the foreground table as one unit;
  `--fg_stem_only yes|no` then selects stem-only or whole-lineage branches

With `stem` and `clade`, every foreground row may use the same nonzero lineage
ID because the units are inferred from tree connectivity. The selected mode and
the corresponding `stem_branch_ids`, `fg_branch_ids`, and
`fg_clade_branch_ids` are recorded in `csubst_scan_units.tsv`.

Rate event/exposure accounting uses the whole descendant foreground clade, so
post-hit branches are reduced by state-aware opportunity instead of being
placed in the non-foreground control.

For foreground file details, see:
[Foreground specification](https://github.com/kfuku52/csubst/wiki/Foreground-specification)

### Support grouped by foreground ID

The existing foreground table also defines grouped support. Assign the same
nonzero lineage ID to paralogs or species assigned to one phenotypic origin,
and distinct IDs to origins to be counted separately. No additional input
file or option is needed. The IDs still define foreground clades under the
usual rules; check the selected branches and `lineage_value` in
`csubst_scan_units.tsv`.

In every unit mode, `support_lineage_count` counts a foreground ID once if
any of its units supports the candidate at the selected event threshold:
`--scan_min_event_pp` for marginal/joint or `--scan_min_event_count` for bridge. Thus six
supporting clade units with IDs `7,7,11,11,13,17` give four supporting
lineage IDs. If every foreground row uses ID `1`, this count is at most one.

`lineage_total` counts IDs with at least one analyzable candidate branch in
the selected scan units. `support_lineage_fraction` divides grouped support
by this total (undefined for a zero total), and `support_lineage_ids` lists
the supporting original IDs in scan-unit order. The ID list uses CSV quoting
when an ID contains a comma, quote or newline.

This annotation describes the supplied grouping; it does not infer gene
duplications or independent phenotypic origins. Existing support thresholds,
scores and P/q values are unchanged. To use ID-level support for discovery,
rerun with `--scan_unit_mode lineage`; `--fg_stem_only` then determines the
branches being scanned.

## Recurrent substitution patterns

Use `--scan_match` to choose which state-change pattern classes to scan:

- `any2any`: any ancestor state to any derived state at the same site
- `any2spe`: any ancestor state to the same specific derived state
- `any2dif`: any ancestor state to at least two different derived states
- `spe2any`: the same specific ancestor state to any derived state
- `spe2spe`: the same specific ancestor state to the same specific derived state
- `spe2dif`: the same specific ancestor state to at least two different derived states
- `dif2any`: at least two different ancestor states to any derived state
- `dif2spe`: at least two different ancestor states to the same specific derived state
- `dif2dif`: at least two different ancestor states to at least two different derived states

`--scan_match all` scans all nine classes. The default is `any2spe`, which is
usually the most direct representation of convergent amino-acid substitutions.

## Important options

- `--scan_unit_mode lineage|stem|clade`: definition of independent foreground
  support units. The default is `clade`.
- `--scan_min_event_pp`: posterior probability threshold for candidate discovery
  and foreground-unit support calls. With `--scan_rate_event_mode
  posterior_sum`, this threshold does not filter event mass used for rate
  P values.
- `--scan_min_support`: minimum number or fraction of foreground units that must
  support a candidate. Integer tokens, including `1`, are counts. Decimal or
  scientific-notation values `<=1` are fractions.
- `--scan_rate_event_mode posterior_sum|called`: event mass used for
  rate-enrichment tests. `posterior_sum` sums matching posterior event mass;
  `called` uses only events passing `--scan_min_event_pp`.
- `--scan_observation joint|marginal|bridge`: observation estimator. Joint is
  the default; an explicit value overrides `--substitution_posterior`.
- `--scan_rate_length raw|sn_rescaled|n_rescaled`: branch-length scale.
  Unspecified values resolve to `raw` for joint/bridge and `n_rescaled` for
  marginal observations.
- `--scan_rate_exposure endpoint|q_weighted|state_aware|raw_branch_length`:
  exposure model. Unspecified values resolve to `endpoint` for joint/bridge
  and `q_weighted` for marginal observations. Joint/bridge requires raw model
  lengths and endpoint exposure. Native 3Di scan requires marginal observations;
  its q_weighted setting resolves to state_aware.
- `--scan_other_scope all|sister`: control branch set for rate-enrichment tests.
  `all` uses all non-foreground branches; `sister` uses sister branches of the
  foreground units.
- `--scan_pvalue_calibration none|candidate_fixed|full_scan`: empirical
  calibration for rate-enrichment P values. `full_scan` reruns candidate
  discovery for each size-binned, non-overlapping foreground-clade permutation.
- `--fg_trait_tree PATH`: use a fitted binary-trait CTMC with `full_scan` and
  `--scan_unit_mode stem` or `clade`. Supply a rooted ultrametric time tree
  with the same topology and tips as the analysis tree. Replicates preserve the number of
  analyzable foreground origins and optionally the number of positive tips
  (`--fg_trait_match_tip_count yes`). See the
  [trait model and input conventions](https://github.com/kfuku52/csubst/blob/master/docs/SCAN_CALIBRATION.md#binary-trait-evolution-on-a-time-tree).
- `--scan_n_permutations`: number of calibration replicates. They are
  parallelized over `--threads`; multiprocessing workers reopen large
  arrays through shared read-only storage. Large joint event/category arrays
  use temporary site files.
- `--nonsyn_recode`: scan standard amino-acid states or recoded nonsynonymous
  states. Native 3Di structural-alphabet recoding requires marginal scan.
- `--scan_site_plot`: write a tree + detected-site summary plot using the
  `csubst sites` plotter. The default format is PDF. If multiple candidate
  patterns share one site, the best-supported candidate represents that site.

For common options, run `csubst scan -h`. To include advanced options, run:

```bash
csubst scan --help-advanced
```

## Output files

By default, outputs are written under `csubst_scan/` with prefix `csubst_`.
Common files include:

- `csubst_scan.tsv`: one row per detected candidate substitution and target class
- `csubst_scan_units.tsv`: unit mode and ID, matched leaves, stem and candidate
  branch IDs, whole-clade rate branch IDs, and sister branch IDs
- `csubst_foreground_branch.txt`: branch IDs assigned to the foreground
- `csubst_scan.tree_site.pdf`: tree + detected-site summary plot, when
  `--scan_site_plot yes`

`csubst scan` does not write `csubst_scan.tree_site.tsv`; the scan result table
itself is `csubst_scan.tsv`.

## PEPC sample output

The historical example uses the bundled alignment of plant
phosphoenolpyruvate carboxylase (PEPC) genes and a separate foreground
file defining the lineages. The settings were `--scan_unit_mode lineage`,
`--fg_stem_only yes`, `--scan_match any2spe`, `--scan_min_event_pp 0.5`,
`--scan_min_support 2`, `--scan_pvalue_calibration none`, and
`--tree_site_plot_format png`. The run reported 78 candidate substitutions from
10 lineage units. The P and q values in the table are analytical rate-enrichment
values, not permutation-calibrated values.

![PEPC csubst scan tree + detected-site summary](csubst-scan-example-pepc-tree-site.png)

Top foreground candidates:

| state_change | codon_site_alignment | support_unit_count | support_fraction | target_event_count | other_event_count | p_rate_enrichment | q_rate_enrichment | site_rate_quantile | aa_bg_conservation |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 778S | 778 | 8 | 0.80 | 7.2607 | 1.7296 | 2.18e-06 | 0.000170 | 0.935 | 1.000 |
| 759A | 759 | 6 | 0.60 | 6.2127 | 1.0093 | 1.51e-05 | 0.000588 | 0.820 | 0.983 |
| 538T | 538 | 4 | 0.40 | 3.9687 | 0.0311 | 0.000193 | 0.00502 | 0.752 | 0.981 |
| 625I | 625 | 5 | 0.50 | 4.9857 | 1.0228 | 0.000312 | 0.00528 | 0.590 | 1.000 |
| 571N | 571 | 4 | 0.40 | 3.9619 | 0.0383 | 0.000339 | 0.00528 | 0.935 | 0.679 |
| 749F | 749 | 3 | 0.30 | 2.9769 | 0.0232 | 0.00119 | 0.0103 | 0.451 | 0.983 |
| 837K | 837 | 3 | 0.30 | 2.9762 | 0.0237 | 0.000697 | 0.00777 | 0.820 | 0.982 |
| 577T | 577 | 4 | 0.40 | 3.9798 | 2.3767 | 0.00178 | 0.0139 | 0.935 | 0.660 |

## Key output columns

- `state_change`: compact candidate label, such as `778S` or `A123T`
- `candidate_event_pp_sum`: posterior probability sum over events used to build
  the candidate
- `support_unit_count`, `support_fraction`, `support_pp_sum`: foreground support
  across foreground units
- `support_unit_ids`, `support_branch_ids`: units and foreground branches
  supporting the candidate
- `lineage_total`, `support_lineage_count`, `support_lineage_fraction`,
  `support_lineage_ids`: support grouped by the original foreground lineage IDs
- `target_event_count`, `other_event_count`: event mass in foreground and control
  branches. With `--scan_rate_event_mode posterior_sum`, these are posterior
  expected counts.
- `target_exposure_branch_length`, `other_exposure_branch_length`: exposure used
  in the foreground-vs-control rate test
- `target_event_rate`, `other_event_rate`, `rate_ratio`: rate summaries
- `p_rate_enrichment`: one-sided foreground enrichment P value from the Poisson
  rate test
- `p_rate_enrichment_empirical`, `p_rate_enrichment_empirical_maxT`: empirical
  permutation-calibrated P values, when enabled
- `q_rate_enrichment`, `q_rate_enrichment_by_trait`,
  `q_rate_enrichment_by_trait_match`: Benjamini-Hochberg corrected analytic Q values
- `q_rate_enrichment_empirical`, `q_rate_enrichment_empirical_by_trait`,
  `q_rate_enrichment_empirical_by_trait_match`: BH correction of candidate-wise
  empirical P values. The maxT P value is already scan-wide family-wise calibrated.
- `site_rate`, `site_rate_categorized`, `site_rate_quantile`: IQ-TREE posterior-mean
  site rate, category representative, and tie-aware mean-rate quantile
- `aa_all_conservation`, `aa_bg_conservation`, `state_all_conservation`,
  `state_bg_conservation`: amino-acid or recoded-state conservation summaries

## Example

```bash
csubst scan \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --scan_unit_mode clade \
  --scan_match any2spe \
  --scan_min_support 0.8 \
  --scan_rate_event_mode posterior_sum \
  --scan_other_scope all \
  --scan_pvalue_calibration full_scan \
  --scan_n_permutations 1000 \
  --threads 8
```

This command reports substitutions shared by at least 80% of foreground units,
uses posterior expected counts for rate tests, and calibrates scan-wide
significance with parallel foreground-clade permutations.
The default `joint` observation model selects `endpoint` exposure and `raw`
branch lengths when those options are omitted.

P and Q columns are written in scientific notation independently of
`--float_digit`; posterior counts and other continuous measurements continue to
use the requested fixed precision.

## Related pages

- [Foreground specification](https://github.com/kfuku52/csubst/wiki/Foreground-specification)
- [csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search)
- [csubst sites](https://github.com/kfuku52/csubst/wiki/csubst-sites)
- [Parallel processing and performance tuning][parallel]

[parallel]: https://github.com/kfuku52/csubst/wiki/Parallel-processing-and-performance-tuning
