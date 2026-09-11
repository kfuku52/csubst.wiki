# csubst inspect

CSUBST 1.16.0 uses [Joint endpoint posterior probabilities](https://github.com/kfuku52/csubst/wiki/Joint-endpoint-posteriors) by default.
See that guide for changes from the marginal estimator and compatibility options.

`csubst inspect` writes branch maps, tree plots, alignment exports, and
ancestral-state tree plots without calculating convergence statistics. It is
useful for checking how CSUBST interprets an input dataset before or after
running `csubst search`.

## Minimal command

```bash
csubst inspect \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt
```

## When to use it

Use `csubst inspect` when you want to:

- confirm branch IDs used by `csubst search` and `csubst sites`
- inspect foreground and marginal branch assignments
- export codon and amino-acid alignments after CSUBST input loading
- generate ancestral amino-acid or codon state tree PDFs
- check 3Di recoding inputs and smoke-test structural-alphabet workflows

## Common options

- `--plot_state_aa no|all|SITE_SPEC`
- `--plot_state_codon no|all|SITE_SPEC`
- `--species_regex`
- `--species_overlap_node_plot`
- `--plot_nonsyn_recode_pca`
- `--plot_nonsyn_recode_pca_3di20`: include the selected 3Di predictor in the PCA
- `--combination_count_max_arity`: maximum arity for exact topology-only counts

Prepare models with [csubst download](https://github.com/kfuku52/csubst/wiki/csubst-download).
The older `--download_prostt5 yes` shortcut is in advanced help; it prepares
ProstT5 and exits without writing inspection results.

For common options, run `csubst inspect -h`. To include advanced options, run:

```bash
csubst inspect --help-advanced
```

## Output files

By default, `csubst inspect` writes into `csubst_inspect/`. Common outputs
include:

- `csubst_alignment_codon.fa`
- `csubst_alignment_aa.fa`
- `csubst_tree.nwk`
- `csubst_branch_id.pdf`
- `csubst_branch_map.tsv`
- `csubst_combination_count.tsv`: exact counts with and without sister pairs
- `csubst_nonsyn_recoding_pca.png` when `--plot_nonsyn_recode_pca yes`
- `csubst_outputs.tsv`: output manifest
- selected ancestral-state tree PDFs

## Related pages

- [PCA of recoding schemes and 3Di predictors](https://github.com/kfuku52/csubst/wiki/Recoding-PCA)
- [Inspect outputs and ancestral state tree plots](https://github.com/kfuku52/csubst/wiki/Ancestral-state-tree-plots)
- [Foreground specification](https://github.com/kfuku52/csubst/wiki/Foreground-specification)
- [csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search)
- [csubst sites](https://github.com/kfuku52/csubst/wiki/csubst-sites)
