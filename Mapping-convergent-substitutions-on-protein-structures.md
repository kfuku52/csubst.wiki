# Mapping convergent substitutions on protein structures

CSUBST maps site-wise convergence signals onto protein structures through
`csubst sites`. The current workflow is:

1. run `csubst search` to identify interesting branch combinations
2. run `csubst sites --pdb ...` on a selected branch set
3. inspect the generated PDF/TSV/PyMOL outputs inside the site-job directory

## Preparation

First, run `csubst search` and inspect `csubst_search/csubst_cb_2.tsv` (or
higher-arity `csubst_cb_K.tsv`) to pick a branch pair or branch set of
interest.

```bash
# Obtain an example dataset
csubst dataset --name PGK

# Run csubst search
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt
```

In the bundled PGK example, branch pair `23,51` is a convenient target for
structure-aware inspection.

## Structure mapping with PyMOL

Before executing this command, ensure that the optional structure-mapping
dependencies for `csubst sites` are installed. See:
[Dependency](https://github.com/kfuku52/csubst/wiki/Dependency)

```bash
csubst sites \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51 \
  --pdb besthit
```

This creates a directory such as `csubst_sites.branch_id23,51/`.

Key outputs include:

- `csubst_sites.<STRUCTURE_ID>.pdf`
- `csubst_sites.<STRUCTURE_ID>.tsv`
- `csubst_sites.<STRUCTURE_ID>.pymol.pse`
- `csubst_sites.<STRUCTURE_ID>.pymol.pdf` when six-view rendering is enabled
- `csubst_sites.<STRUCTURE_ID>.fa`
- `csubst_sites.outputs.tsv`
- `csubst_sites.tree_site.pdf/png/svg`
- `csubst_sites.state.pdf` and related TSVs in intersection mode

By default, `--pdb besthit` searches the configured structure databases in the
priority order given by `--database` (default:
`pdb,alphafill,alphafold`).

Useful knobs:

- `--database`
- `--database_timeout`
- `--database_evalue_cutoff`
- `--database_minimum_identity`
- `--user_alignment` to supply your own protein alignment for residue mapping

The main structure-linked PDF summarizes site-wise convergence/divergence and
structure coordinates for the selected branch set.

The PyMOL session colors sites using the current probability thresholds:

- red: convergent sites above `--min_combinat_prob`
- blue: divergent sites above `--min_combinat_prob`
- dark gray: branch-specific substitutions above `--min_single_prob`
- light gray: all other mapped sites

## What to inspect in the TSV

`csubst_sites.<STRUCTURE_ID>.tsv` contains:

- alignment coordinates (`codon_site_alignment`, `nuc_site_alignment`)
- site-wise `OCN*` / `OCS*` statistics
- branch-wise substitution probabilities (`N_sub_*`, `S_sub_*`)
- inferred codons/amino acids on the target branches
- structure coordinates when `--pdb` mapping succeeds
- optional UniProt annotations when enabled

Manual inspection of `csubst_sites.<STRUCTURE_ID>.fa` is recommended to confirm
that the structure sequence aligns sensibly to the input alignment.

## UCSF Chimera export

If you want Chimera attribute files, run `csubst sites` with both
`--untrimmed_cds` and `--export2chimera yes`:

```bash
csubst sites \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51 \
  --untrimmed_cds untrimmed_cds.fa.gz \
  --export2chimera yes
```

This adds files such as:

- `csubst_sites_<query>.chimera.txt`
- `csubst_sites_<query>.fasta`

These are intended for manual structure workflows such as homology modeling plus
attribute coloring in UCSF Chimera.

## Higher-order branch sets

You can map convergence in more than two branches by passing more branch IDs to
`--branch_id` (for example `23,37,51`). The output directory and TSV columns
expand accordingly.
