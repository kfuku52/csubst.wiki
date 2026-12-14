# Interpreting output files of `csubst sites`

After [`csubst sites`](https://github.com/kfuku52/csubst/wiki/csubst-sites), open `csubst.pdf` to see
how support for substitutions varies along the alignment. Use
`csubst.tsv` to read the values for individual sites. Each selection
of branches has its own results directory.

The [phosphoglycerate kinase (PGK) example](https://github.com/kfuku52/csubst/wiki/csubst-dataset)
compares branch 23, leading to one opossum gene copy, with branch
51, leading to a clade of eight placental mammal sequences. Look
for the first directory below for that pair. The other two illustrate
how [site modes](https://github.com/kfuku52/csubst/wiki/csubst-site-modes) affect directory names.

- `csubst_sites/csubst.branch_id23,51`
- `csubst_sites/csubst.lineage.branch_id63,2`
- `csubst_sites/csubst.set.any.expr23_minus_51`

File names below are relative to that job directory and use the default
`csubst` prefix. A custom `--output_prefix` changes both directory and file
stems. The run log is outside these job directories, at `csubst_sites/csubst.log`
by default.

## Basic run

Use the files from the [PGK workflow](https://github.com/kfuku52/csubst/wiki/Typical-workflow).
The legacy command name `csubst site` still works.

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

- `csubst.outputs.tsv`

Written by default (`--output_manifest yes`). This manifest lists generated
files, output kinds, branch IDs, file sizes, plotting settings, and skip notes.
It is the quickest way to see which optional outputs were produced for a given
site job.

### 2) Site-level summary PDF

- `csubst.pdf`
- `csubst.<PDB_ID>.pdf` when `--pdb` is used

This is the main bar-chart style summary of convergence/divergence and
branch-wise substitution probabilities along the alignment.

### 3) Site-level summary table

- `csubst.tsv`
- `csubst.<PDB_ID>.tsv` when `--pdb` is used

This table contains per-codon-site probabilities/statistics such as `OCN*`,
`OCS*`, branch-wise substitution probabilities, inferred branch states, gap
rates, and optional structure annotations.

`codon_site_alignment` is 1-based on the original codon alignment. In contrast,
the `site` key in search's optional `s` / `bs` / `cs` / `cbs` tables is 0-based;
convert the index explicitly before joining the tables.

### 4) Substitution-pattern summary

- `csubst.state.pdf`
- `csubst.state_N.tsv`
- `csubst.state_S.tsv`

These files are produced in `intersection` mode, including single-branch runs,
when `--site_state_plot yes` (default).

`csubst.state.pdf` compares substitution-pattern usage in all branches vs
the target branches:

- upper panels: total probabilities/counts by ancestral/derived state pairs
- middle panels: site-specificity profiles (`site_tsi`, based on Yanai's tau)
- lower panels: the maximum patristic distance between branch parents in each
  substitution category (`max_dist_bl`, also available as `max_dist_parent_bl`).
  The historical values are in `max_dist_bl_legacy`.

The TSV files are the raw data for this plot.

### 5) Tree + site summary outputs

- `csubst.tree_site.pdf/png/svg`
- `csubst.tree_site.tsv`

These are produced when `--tree_site_plot yes` (default). The figure format is
controlled by `--tree_site_plot_format`.

Interpretation:

- left panel: phylogeny, highlighted target branches, branch IDs, and optional
  species-overlap node markers
- right panel: amino-acid states at top-ranked convergent/divergent sites
- the effective plotting threshold comes from:
  - `--min_combinat_prob` in multi-branch intersection mode
  - `--min_single_prob` in lineage mode and single-branch mode
  - in set mode, `N_set_expr` after branch support is thresholded with
    `--min_single_prob`; selected sites are ranked by `N_set_expr_prob`

Relevant controls:

- `--min_single_prob`
- `--min_combinat_prob`
- `--tree_site_plot_max_sites`
- `--species_regex`
- `--species_overlap_node_plot`

![Tree + site summary (PGK example)](tree-site-summary-pgk.png)

### 6) Lineage-mode tree

- `csubst.tree.pdf`

This extra tree output is generated only in `lineage` mode.

### 7) Optional VESM-35M outputs

With `--vep_model vesm-35m`, outputs additionally include:

- `csubst.vesm.tsv`: one row per scored atomic amino-acid substitution
- `csubst.vesm_tree_site.tsv`: representatives used in the VESM plot
- `csubst.vesm_tree_site.pdf/png/svg`: tree + branch-by-site VESM plot

When `--pdb` is also used, the structure ID is inserted before `.vesm`, for
example `csubst.<PDB_ID>.vesm.tsv`. Marker size in the plot represents
substitution posterior probability and color represents VESM LLR; lower LLR
indicates a more deleterious predicted effect.

VESM also appends branch/event score columns and the aggregated
`vesm_structure_llr` value to the main site table. It requires a full-length
codon alignment and currently supports `intersection` and `lineage` modes with
`--nonsyn_recode no`.

## When `--pdb` is used

Additional files can include:

- `csubst.<PDB_ID>.pymol.pse`
- `csubst.<PDB_ID>.pymol.pdf` when six-view rendering is enabled
- `csubst.<PDB_ID>.fa`
- `csubst_<query>.chimera.txt` when `--export2chimera yes`
- `csubst_<query>.fasta` when Chimera export files are written

When `--pdb` is active, UniProt feature annotations can also be appended to
`csubst.<PDB_ID>.tsv`. See:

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
