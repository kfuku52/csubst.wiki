# Interpreting output files of `csubst sites`

This page keeps the historical `...csubst-site` URL for compatibility, but the
current primary command is `csubst sites` (`csubst site` remains a legacy
alias).

`csubst sites` writes branch-set-specific results into per-job directories such
as:

- `csubst_site.branch_id23,51`
- `csubst_site.lineage.branch_id63,2`
- `csubst_site.set.any.expr23_minus_51`

## Basic run

```bash
# Example (after csubst search)
csubst sites \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51
```

If you also pass `--pdb`, structure-linked files are added inside the same
site-job directory.

## Main output files

### 1) Output manifest

- `csubst_site.outputs.tsv`

Written by default (`--site_output_manifest yes`). This manifest lists generated
files, output kinds, branch IDs, file sizes, plotting settings, and skip notes.
It is the quickest way to see which optional outputs were produced for a given
site job.

### 2) Site-level summary PDF

- `csubst_site.pdf`
- `csubst_site.<PDB_ID>.pdf` when `--pdb` is used

This is the main bar-chart style summary of convergence/divergence and
branch-wise substitution probabilities along the alignment.

### 3) Site-level summary table

- `csubst_site.tsv`
- `csubst_site.<PDB_ID>.tsv` when `--pdb` is used

This table contains per-codon-site probabilities/statistics such as `OCN*`,
`OCS*`, branch-wise substitution probabilities, inferred branch states, gap
rates, and optional structure annotations.

### 4) Substitution-pattern summary

- `csubst_site.state.pdf`
- `csubst_site.state_N.tsv`
- `csubst_site.state_S.tsv`

These files are produced only in `intersection` mode, and only when
`--site_state_plot yes` (default).

`csubst_site.state.pdf` compares substitution-pattern usage in all branches vs
the target branches:

- upper panels: total probabilities/counts by ancestral/derived state pairs
- middle panels: site-specificity profiles (`site_tsi`, based on Yanai's tau)
- lower panels: inter-branch distance distributions for substitution categories

The TSV files are the raw data for this plot.

### 5) Tree + site summary outputs

- `csubst_site.tree_site.pdf/png/svg`
- `csubst_site.tree_site.tsv`

These are produced when `--tree_site_plot yes` (default). The figure format is
controlled by `--tree_site_plot_format`.

Interpretation:

- left panel: phylogeny, highlighted target branches, branch IDs, and optional
  species-overlap node markers
- right panel: amino-acid states at top-ranked convergent/divergent sites
- the effective plotting threshold comes from:
  - `--min_combinat_prob` in normal intersection/set modes
  - `--min_single_prob` in lineage mode and single-branch mode

Relevant controls:

- `--min_single_prob`
- `--min_combinat_prob`
- `--tree_site_plot_max_sites`
- `--species_regex`
- `--species_overlap_node_plot`

![Tree + site summary (PGK example)](tree-site-summary-pgk.png)

### 6) Lineage-mode tree

- `csubst_site.tree.pdf`

This extra tree output is generated only in `lineage` mode.

## When `--pdb` is used

Additional files can include:

- `csubst_site.<PDB_ID>.pymol.pse`
- `csubst_site.<PDB_ID>.pymol.pdf` when six-view rendering is enabled
- `csubst_site.<PDB_ID>.fa`
- `csubst_site_<query>.chimera.txt` when `--export2chimera yes`
- `csubst_site_<query>.fasta` when Chimera export files are written

When `--pdb` is active, UniProt feature annotations can also be appended to
`csubst_site.<PDB_ID>.tsv`. See:

- `--uniprot_feature_types`
- `--uniprot_include_redundant`

For a full structure workflow, see:
[Mapping convergent substitutions on protein structures](https://github.com/kfuku52/csubst/wiki/Mapping-convergent-substitutions-on-protein-structures)

## Notes on modes

- `intersection`: the standard combinatorial-sites workflow
- `lineage`: branch-by-branch summaries along an ancestor-to-descendant path
- `set,SUBTYPE,EXPR`: set algebra on branch-wise nonsynonymous substitution
  support
- a single branch ID in `intersection` mode triggers single-branch substitution
  mapping rather than combinatorial mapping

For mode-specific behavior, see:
[csubst sites modes](https://github.com/kfuku52/csubst/wiki/csubst-site-modes)
