`csubst site` writes branch-specific convergence summaries to `csubst_site.branch_id*/`.
This page explains the main output files and how to interpret them.

## Basic run

```bash
# Example (after csubst analyze)
csubst site \
--alignment_file alignment.fa.gz \
--rooted_tree_file tree.nwk \
--branch_id 23,51
```

If you also pass `--pdb`, structure-linked files are added (see below).

## Main output files

### 1) Site-level summary PDF

- `csubst_site.pdf` (or `csubst_site.<PDB_ID>.pdf` when `--pdb` is used)
- This figure summarizes convergence/divergence and branch-wise substitutions along alignment codon positions.
- Red/blue bars indicate nonsynonymous convergence/divergence signals; gray indicates synonymous/background context.

### 2) Site-level summary table

- `csubst_site.tsv` (or `csubst_site.<PDB_ID>.tsv` with `--pdb`)
- Contains per-codon-site probabilities/statistics (e.g., `OCN*`, `OCS*`, branch-wise substitution probabilities, states/codons per foreground branch, gap rates).
- In this table, site-wise `OCN*`/`OCS*` values correspond to per-site convergence-related probabilities (see Fukushima & Pollock 2023 for notation details).

### 3) Substitution-pattern summary

- `csubst_site.state.pdf`
- `csubst_site.state_N.tsv`
- `csubst_site.state_S.tsv`

`csubst_site.state.pdf` summarizes substitution-pattern usage in all branches vs target branches:
- Upper panels: total probabilities/counts by ancestral/derived state pairs.
- Middle panels: site-specificity profiles (`site_tsi`, based on Yanai's tau).
- Lower panels: distribution of inter-branch distances for substitution patterns.

The TSV files are raw data for this plot.

### 4) Tree + site summary plot

- `csubst_site.tree_site.pdf/png/svg` (format depends on `--tree_site_plot_format`)
- `csubst_site.tree_site.tsv`

Enable with:

```bash
csubst site \
--alignment_file alignment.fa.gz \
--rooted_tree_file tree.nwk \
--branch_id 23,51 \
--tree_site_plot yes \
--tree_site_plot_format png \
--tree_site_plot_min_prob 0.5
```

Interpretation:
- Left panel: phylogeny, highlighted focal clades, internal branch IDs, and branch-length scale bar.
- Right panel: amino-acid states at top-ranked convergent/divergent sites.
- Header labels (`Convergent sites`, `Divergent sites`) show plotted counts and threshold (`PP ≥ ...`) based on `--tree_site_plot_min_prob`.

![Tree + site summary (PGK example)](tree-site-summary-pgk.png)

## When `--pdb` is used (structure-linked extras)

Additional files include:
- `csubst_site.<PDB_ID>.pymol.pse` (PyMOL session)
- `csubst_site.<PDB_ID>.fa` (alignment between query and structure sequence)
- `csubst_site_<query>.chimera.txt` (for Chimera attribute mapping, depending on options)

When `--pdb` is used, UniProt feature annotations can also be appended to `csubst_site.<PDB_ID>.tsv`.
See:
- `--uniprot_feature_types`
- `--uniprot_include_redundant`

For detailed structural visualization workflows, see:
[Mapping convergent substitutions on protein structures](https://github.com/kfuku52/csubst/wiki/Mapping-convergent-substitutions-on-protein-structures)

## Higher-order branch sets

`csubst site` also supports >2 target branches by passing more branch IDs (e.g., `--branch_id 23,37,51`).
