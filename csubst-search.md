# csubst search

`csubst search` estimates how often
independent branches of a gene tree acquired the same amino acid at
the same site. Start with a rooted tree and an alignment of coding
sequences. Supply a [foreground file](https://github.com/kfuku52/csubst/wiki/Foreground-specification)
to label lineages of particular interest.

By default, the search writes one row per evaluated branch pair in
`csubst_search/csubst_cb_2.tsv`. Read `OCNany2spe` for the estimated
number of convergent amino acid changes and `omegaCany2spe` for the
convergence ratio relative to synonymous changes.

The [typical workflow](https://github.com/kfuku52/csubst/wiki/Typical-workflow) analyzes vertebrate
phosphoglycerate kinase (PGK) genes. The same dataset illustrates
[alignment filtering](https://github.com/kfuku52/csubst/wiki/Effects-of-alignment-filtering),
[expectation models](https://github.com/kfuku52/csubst/wiki/Choosing-an-expectation-model),
[extreme ωC values](https://github.com/kfuku52/csubst/wiki/Interpreting-extreme-omegaC-values)
and [statistical significance](https://github.com/kfuku52/csubst/wiki/Statistical-significance-of-molecular-convergence).

## Minimal command

```bash
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt
```

The command assumes the [input files](https://github.com/kfuku52/csubst/wiki/Preparing-CSUBST-inputs)
are in the current directory. Since version 1.16.0, the default
estimator uses [joint endpoint probabilities](https://github.com/kfuku52/csubst/wiki/Joint-endpoint-posteriors).
Older workflows may use the alias `csubst analyze`.

## When to use it

Use `csubst search` when you want to:

- calculate convergence-rate metrics such as `omegaC`, `dNC`, and `dSC`
- compare foreground branch combinations with background or marginal branches
- run higher-order convergence searches with `--max_arity`
- export branch, site, or branch-site summary tables for downstream analyses

Run `csubst doctor` first when working with a new dataset.

## Important inputs

- `--alignment_file`: in-frame codon alignment in FASTA format
- `--rooted_tree_file`: rooted tree in Newick format
- `--foreground`: foreground lineage file
- `--iqtree_model` defaults to `ECMK07_GY0K+F+R4` for a new fit. IQ-TREE estimates
  one multiplier for all nonsynonymous ECMK07 exchangeabilities across the alignment.
- `--iqtree_*` paths can supply an existing fit. When reusing all five files
  supplied explicitly, CSUBST uses their fitted model. Keep the matching checkpoint for
  `ECMK07_GY0K`.

## Common options

- `--max_arity`: maximum number of branches in a combination
- `--min_ocn_site_pp 0.5` restricts OCN cutoff sums to sites with combination-level
  event probability ≥ 0.5. Each retained site contributes its probability.
  Use `cutoff_OCNany2spe` to reproduce the default OCN cutoff from an output
  table. Ordinary OCN and ωC use the original posterior mass. The default is 0.
- `--high_order_pruning all_cutoffs` (default) expands subsets that pass every
  cutoff. With `ocn_bound`, the OCN minimum alone determines subset eligibility
  and hits must meet all cutoffs. The broader pool can exceed `--max_combination`
  and displace subsets with high ωC. `auto` chooses by cutoff expression.
- `--foreground`, `--fg_format`, `--fg_exclude_wg`: foreground definition
- `--expectation_method`: `codon_model` by default. The experimental urn requires `--expectation_method urn`.
- `--asrv auto`: for supported Wallenius urn analyses, `empirical_all` learns site weights
  and destination rates from all eligible branches and fixes each branch's observed
  nonsynonymous and synonymous totals separately.
- `--urn_estimator` applies only to `empirical_all`. Since CSUBST 1.19.17,
  omitting both `--urn_estimator` and `--urn_n_site_rates` selects
  `--urn_estimator independent`. With shared endpoint posteriors and masks,
  it fits site weights, branch effort and parent-to-destination rates
  separately for nonsynonymous (N) and synonymous (S) changes. Each fit
  uses its own changes and selects shrinkage toward uniform site weights
  by leave-one-branch-out validation. Rates use a 0.5-count destination
  prior for changes between amino acids (N) or within synonymous codon
  families (S).
  Explicit `--urn_estimator independent` conflicts with either value of
  `--urn_n_site_rates`.
- `--urn_n_site_rates n|ns` applies only to `empirical_all` and `empirical`.
  With `empirical_all`, `--urn_estimator pooled` or `--urn_n_site_rates n`
  selects the 1.19.16 default, with pooled N+S exposure for amino acid
  route rates and N-only site weights for nonsynonymous changes.
  `--urn_n_site_rates ns` also pools N+S for those weights (1.19.15 default).
- `--asrv empirical` holds out both branches of each pair when fitting.
  It accepts `--urn_n_site_rates n` (default) or `--urn_n_site_rates ns`
  but does not accept `--urn_estimator`.
- `--urn_n_regions 1-100,201-300` optionally fixes each branch's N total in
  each prespecified interval and in the remaining sites with the experimental
  `empirical_all` urn. Use 1-based inclusive codon positions from the original alignment.
- `--pseudocount_mode`: pseudocount behavior
- `--output_stat`: which convergence/divergence statistic groups to keep
- `--pair_posterior joint --output_stat any2spe`: use joint observed counts for arity-two branch pairs
- `--b`, `--s`, `--bs`, `--cs`, `--cbs`: optional output table controls

For common options, run `csubst search -h`. To include advanced options, run:

```bash
csubst search --help-advanced
```

For joint codon Wallenius expectations, `--asrv auto` selects `empirical_all`
for destination-based statistics at every arity, including pairs. Settings
such as source-specific statistics or count P values select `each` under `auto`.

Wallenius urn expectations default to `--urn_wallenius_expectation auto`,
which uses exact calculations where available and a mean approximation
otherwise. Use `quadrature` to check numerical precision for concentrated
site weights. With joint endpoints, `--asrv file --asrv_posterior_draws N`
averages expected overlaps over shared site-rate assignments for sensitivity
analysis.
See [urn expectations and calibration](https://github.com/kfuku52/csubst/blob/master/docs/URN_CALIBRATION.md).

For new IQ-TREE fits, the default `ECMK07_GY0K+F+R4` estimates one
nonsynonymous rate multiplier on ECMK07's empirical exchangeabilities. Use
`--iqtree_model ECMK07+F+R4` to fit with fixed ECMK07 exchangeabilities or
reuse a compatible inferred fit made with that model, including the bundled
PGK and plant phosphoenolpyruvate carboxylase (PEPC) fits. See [Choosing a codon model](https://github.com/kfuku52/csubst/wiki/Choosing-a-codon-model)
for a worked comparison of observed counts, expected counts and ωC.

When reusing an IQ-TREE fit, keep its matching `.ckp.gz` and the verbose
`.log` for `+F`. The multiplier in the checkpoint is used in both ancestral
inference and the codon-model expectation. The text report's `omega_E` is a
derived N/S ratio.

If an inferred fit leaves the multiplier at its starting value of 1,
CSUBST checks the likelihood at nearby multipliers. When the likelihood
improves, CSUBST retries with a minimum codon frequency of 0.0001 and
uses the refit after verifying its likelihood. Keep the fitted checkpoint
with the IQ-TREE output files so CSUBST can recover the frequencies used in
the fitted model.

For `--epistasis_pdb besthit` in exploratory structure weighting,
`--database_search local` selects local BLAST+ and MMseqs2 searches.
Choose providers with `--epistasis_database` and supply their database prefixes
with `--blastp_db` and `--mmseqs_db`.
See [local sequence searches](https://github.com/kfuku52/csubst/wiki/Mapping-convergent-substitutions-on-protein-structures#local-sequence-searches)
for database preparation and the scope of local mode.

## Foreground trait simulation

With `--fg_clade_permutation N`, add `--fg_trait_tree PATH` to use a fitted
two-state trait model on a rooted ultrametric time tree. The tree must match
the rooted analysis topology and tips. The model draws clade stems with the observed
number of analyzable origins. Use `--fg_trait_match_tip_count yes` to also
preserve the positive tip count. This option requires an exhaustive search
through `--max_arity`. See the
[trait CTMC and search calibration details](https://github.com/kfuku52/csubst/blob/master/docs/HIGHER_ORDER_SEARCH.md#foreground-clade-permutations).

## Output files

By default, outputs are written under `csubst_search/` with prefix `csubst_`.
Common files include:

- `csubst_cb_2.tsv` or `csubst_cb_K.tsv`
- `csubst_cb_stats.tsv`
- `csubst_b.tsv`
- optional `csubst_s.tsv`, `csubst_bs.tsv`, `csubst_cs.tsv`, and `csubst_cbs.tsv`

When rerunning in the same output directory and prefix, previous search tables
are preserved in `.csubst_search_history/<run-id>/`. This also retires old
higher-arity tables when the new run stops earlier. Unrelated files stay in
place. `csubst_search_run.json` records the current tables, archived paths, and
`running`, `complete`, or `failed` status. Consume only completed runs as final
results; partial failed-run tables remain available for diagnosis. History is
retained until you remove it. With a custom prefix, the run record is named
`<prefix>_search_run.json`.

After a forced stop, copy the output directory with its hidden history before
retrying. To recover a previous complete run, use the table list in its
archived run record. Recover into a separate directory and verify every listed
table belongs to that run. The [manual recovery procedure](https://github.com/kfuku52/csubst/blob/master/docs/CLI_SAFETY.md)
covers interrupted archive moves. If any table cannot be identified, start
from the original inputs in a fresh output directory.

For output interpretation, see:
[Interpreting output files of `csubst search`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-analyze)

## Related pages

- [Foreground specification](https://github.com/kfuku52/csubst/wiki/Foreground-specification)
- [Structural alphabet predictors](https://github.com/kfuku52/csubst/wiki/Structural-alphabet-predictors)
- [Codon frequency estimation](https://github.com/kfuku52/csubst/wiki/Codon-frequency-estimation)
- [Analysis of higher-order convergence](https://github.com/kfuku52/csubst/wiki/Analysis-of-higher-order-convergence)
- [Parallel processing and performance tuning](https://github.com/kfuku52/csubst/wiki/Parallel-processing-and-performance-tuning)
- [csubst sites](https://github.com/kfuku52/csubst/wiki/csubst-sites)
- [csubst benchmark](https://github.com/kfuku52/csubst/wiki/csubst-benchmark)
