# Inspect outputs and ancestral state tree plots

A tree of inferred ancestral states helps you trace a substitution at
one alignment position. If several tips share an amino acid, inspect
the nodes above them to see whether the change may have occurred once
in a common ancestor or independently on separate branches.

Use [`csubst inspect`](https://github.com/kfuku52/csubst/wiki/csubst-inspect) to label branches, check
the alignment and plot codons or amino acids at selected positions.
The plots show estimates based on the alignment and fitted model.

## What `csubst inspect` writes

By default, `csubst inspect` writes into `csubst_inspect/` with file names that
start with `csubst_`. Common outputs include:

- `csubst_alignment_codon.fa`
- `csubst_alignment_aa.fa`
- `csubst_alignment_3di.fa` when `--nonsyn_recode 3di20`
- `csubst_tree.nwk`
- `csubst_branch_id.pdf` and related tree-label variants
- `csubst_branch_map.tsv` plus trait-specific branch maps
- `csubst_site_index_map.tsv` when site filtering changes the internal site axis
- `csubst_combination_count.tsv`: exact topology-only counts through
  `--combination_count_max_arity` (default 10), without enumerating combinations
- `csubst_outputs.tsv`: generated-file manifest

With `--plot_nonsyn_recode_pca yes`, inspection also writes
`csubst_nonsyn_recoding_pca.png`. Add `--plot_nonsyn_recode_pca_3di20 yes`
to include the predictor selected by `--sa_backend`; see the
[recoding PCA guide](https://github.com/kfuku52/csubst/wiki/Recoding-PCA).

Use `inspect` when you want branch maps, alignment exports, ancestral-state tree
plots, or 3Di smoke-mode diagnostics without running convergence statistics.

## State-plot options

`csubst inspect` accepts:

- `--plot_state_aa no|all|SITE_SPEC`
- `--plot_state_codon no|all|SITE_SPEC`

`SITE_SPEC` supports two forms:

- `2,5,10`: one multi-page PDF with one selected site per page
- `2-5-10`: one single-page PDF with concatenated site labels

Notes:

- `all` writes one multi-page PDF covering all sites in the input alignment.
- `no` disables the plot and is the default. `yes` is not accepted; use `all`
  or a site specification to enable plotting.
- Site numbers are the original 1-based codon positions in the input alignment.
  Alignment exports and state-tree plots are generated before CSUBST applies
  internal invariant-tip site filtering.

## Output file names

State-tree PDFs are written directly into `csubst_inspect/`; there are no longer
separate `csubst_plot_state_*` directories.

Examples:

- `csubst_state_TRAIT_aa_all.pdf`
- `csubst_state_TRAIT_aa_2,5,10.pdf`
- `csubst_state_TRAIT_codon_417.pdf`
- `csubst_state_TRAIT_codon_2-5-10.pdf`

The exact trait token depends on the foreground table columns. When no explicit
trait names are supplied, placeholder trait names may be omitted from the final
file name.

## Example run

In an empty directory, copy the [phosphoglycerate kinase (PGK) example](https://github.com/kfuku52/csubst/wiki/csubst-dataset).
The alignment has 417 codons. The command requests amino acid plots for
all sites and a codon plot for the last site.

```bash
# Prepare bundled test data
csubst dataset --name PGK

# Inspect alignments, branch maps, and ancestral-state trees
csubst inspect \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --plot_state_aa all \
  --plot_state_codon 417
```

This writes the standard inspect outputs plus selected state-tree PDFs into
`csubst_inspect/`.

## What the plots show

- `--plot_state_aa`:
  ancestral amino-acid states are shown on internal nodes with posterior-aware
  logos; leaves show observed states.
- `--plot_state_codon`:
  codon-state trees are rendered in the same layout using codon labels.

PGK amino-acid example (alignment site 323):

![Ancestral state plot example (PGK site 323)](ancestral-state-plot-example-pgk-site323.png)

PGK codon example (alignment site 417):

![Ancestral codon state plot example (PGK site 417)](ancestral-state-plot-example-pgk-codon-site417.png)

## Performance notes

State-tree plotting uses the standard runtime controls:

- `--threads`
- `--blas_threads`

Work partitioning is selected automatically; the old `--parallel_backend` and
`--parallel_chunk_factor` options have been removed.

Large alignments can still generate large PDFs, so it is often better to start
with a focused site list before using `all`.
