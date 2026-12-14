# Mapping convergent substitutions on protein structures

Residues far apart in a sequence can lie close together in a folded
protein. After identifying convergent amino acid changes, you can
use [`csubst sites`](https://github.com/kfuku52/csubst/wiki/csubst-sites) to map their alignment positions
to residues in a Protein Data Bank (PDB) structure and inspect the
result in PyMOL.

## Preparation

This example uses the [phosphoenolpyruvate carboxylase (PEPC) dataset](https://github.com/kfuku52/csubst/wiki/csubst-dataset),
which contains 71 plant gene sequences. Start by identifying branches
on its own gene tree. The search uses the full-length alignment to
preserve residue positions. Its foreground file assigns the same label
to several clades, so `--fg_exclude_wg no` allows comparisons between them.

```bash
# Obtain the PEPC example in an empty directory
csubst dataset --name PEPC

# Run csubst search
csubst search \
  --alignment_file untrimmed_cds.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --fg_exclude_wg no
```

Use a full-length codon alignment when the same alignment will be used for
structure search or residue mapping. Trimming columns shortens the protein query
and removes residue-coordinate context. CSUBST treats gaps as missing data, so
gapped columns do not need to be removed for this purpose.

The PEPC file `untrimmed_cds.fa.gz` covers all 71 tree tips. The
similarly named file in the phosphoglycerate kinase (PGK) dataset
contains a single human coding sequence for coordinate mapping.

The commands below use PEPC branches `23,51` to demonstrate the
interface. Those numbers refer to different branches on the PGK tree.
Choose your pair from `csubst_search/csubst_cb_2.tsv` for the tree
you are analyzing.

The bundled IQ-TREE intermediates belong to the trimmed `alignment.fa.gz`.
Using `untrimmed_cds.fa.gz` requires a separate IQ-TREE reconstruction, so the
first full-length run takes longer than the basic bundled test.

## Structure mapping with PyMOL

Install [PyMOL and MAFFT](https://github.com/kfuku52/csubst/wiki/Installation-and-test-run#structure-mapping)
before running `csubst sites` with `--pdb`.

```bash
csubst sites \
  --alignment_file untrimmed_cds.fa.gz \
  --rooted_tree_file tree.nwk \
  --iqtree_model ECMK07_GY0K+F+R4 \
  --branch_id 23,51 \
  --pdb besthit
```

The `--iqtree_model` setting matches the default search fit above.

This creates a directory such as `csubst_sites/csubst.branch_id23,51/`.
This path uses the default `--outdir csubst_sites --output_prefix csubst`;
the file names below are relative to that directory.

Key outputs include:

- `csubst.<STRUCTURE_ID>.pdf`
- `csubst.<STRUCTURE_ID>.tsv`
- `csubst.<STRUCTURE_ID>.pymol.pse`
- `csubst.<STRUCTURE_ID>.pymol.pdf` when six-view rendering is enabled
- `csubst.<STRUCTURE_ID>.fa`
- `csubst.outputs.tsv`
- `csubst.tree_site.pdf/png/svg`
- `csubst.state.pdf` and related TSVs in intersection mode

In the structure and variant-event TSVs, find the author residue identifier in
`pdb_residue_label_<object>_<chain>`. For example, `10`, `10A`, and `11` are
three distinct residues. Zero and negative author numbers are valid, and a
blank field means unmapped. Rows restored after site filtering can carry the
standard TSV missing value `NA`. Import this column as text. PyMOL coloring and
contact calculations use the exact label in its chain. The existing integer
`codon_site_pdb_<object>_<chain>` column is retained for older scripts.

By default, `--pdb besthit` searches the configured structure databases in the
priority order given by `--database` (default:
`swissmodel,pdb,alphafold,alphafill`).

Online Swiss-Prot similarity searches identify requests as CSUBST and include
the maintainer contact required by NCBI. Set `NCBI_EMAIL` to override it.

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

## Local sequence searches

Local search support is available in CSUBST 1.17.2 on `master`.
Follow the [structure mapping installation steps](https://github.com/kfuku52/csubst/wiki/Installation-and-test-run#structure-mapping)
to install the current source, PyMOL, and MAFFT.
Install the required search executables and prepare the target databases separately.

Use `--database_search local` to keep the query sequence on the machine running
CSUBST. The default `remote` uses online sequence-search services. Local mode
uses executables on `PATH` and the prebuilt databases you supply.

- For `swissmodel`, `alphafold`, or `alphafill`, pass the BLAST+ protein
  database prefix with `--blastp_db`. Use a Swiss-Prot database that retains
  canonical UniProt accessions, for example one prepared from Swiss-Prot FASTA
  with `makeblastdb -dbtype prot -parse_seqids`. The providers share a single
  BLAST+ search per query.
- For `pdb`, pass the MMseqs2 protein database prefix with `--mmseqs_db`.
  Use a protein-only PDB FASTA and preserve PDB entry identifiers when creating
  the database with `mmseqs createdb`. Headers such as `4HHB_1`, `4HHB_A`,
  and `pdb_00004hhb.A` identify entries. Local PDB hits are ranked by E-value
  and bit score, then screened by the configured chain limit.

For example, select the PDB and AlphaFold providers and supply both databases.
The paths below are prefixes, with no index filename extension.

```bash
csubst sites \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51 \
  --pdb besthit \
  --database pdb,alphafold \
  --database_search local \
  --mmseqs_db /data/mmseqs/pdb \
  --blastp_db /data/blast/swissprot
```

If you have only one search tool, use `--database pdb` for MMseqs2 or
`--database alphafold` for BLAST+ and supply the corresponding DB prefix.
The database release and local ranking affect which structure is selected.
During one `sites` run, branch combinations with identical queries and local
search settings reuse the search results in memory.
Local search failures exit with an error, and empty results advance through the
configured providers in local mode. Structure downloads and UniProt annotation
requests can still use public hit identifiers online.
BLAST+ usage reporting is disabled for local searches.

The same local search options apply to `csubst search --epistasis_pdb besthit`
for exploratory structure weighting. Use `--epistasis_database` to choose the
provider order in that command.

## AlphaFold DB model versions

Both best-hit commands default to `--alphafold_version latest`. CSUBST asks
the AlphaFold DB prediction API for the current F1 model of each candidate
accession and downloads its PDB file into the shared structure cache. Branch
jobs in one run can share the metadata lookup. A new run checks the API again.
The log reports the selected model ID and version. The cache manifest beside
the PDB records the download URL.

To repeat a run with the same model version, add `--alphafold_version 6`.
A pin reuses the matching cached PDB without contacting AlphaFold DB. On a
cache miss, CSUBST requests that version. If the file is unavailable, CSUBST
reports the accession and version and continues to the next hit or provider.
To repeat the analysis with the exact same structure regardless of BLAST
ranking, pass the saved PDB path to `--pdb` or `--epistasis_pdb`.

## What to inspect in the TSV

`csubst.<STRUCTURE_ID>.tsv` contains:

- alignment coordinates (`codon_site_alignment`, `nuc_site_alignment`)
- site-wise `OCN*` / `OCS*` statistics
- branch-wise substitution probabilities (`N_sub_*`, `S_sub_*`)
- inferred codons/amino acids on the target branches
- structure coordinates when `--pdb` mapping succeeds
- optional UniProt annotations when enabled

Manual inspection of `csubst.<STRUCTURE_ID>.fa` is recommended to confirm
that the structure sequence aligns sensibly to the input alignment.

`--untrimmed_cds` does not replace `--alignment_file` for structure search. It
is used to restore original gene coordinates and for Chimera export. To preserve
the complete structure-search query, provide the full-length codon alignment as
`--alignment_file`, as in the examples above.

## Optional VESM-35M scoring

Selected amino-acid substitutions can also be scored with VESM-35M. Install the
optional dependencies, prepare the model resource, and use a full-length codon
alignment:

```bash
python -m pip install "csubst[vep] @ git+https://github.com/kfuku52/csubst"
csubst download --resource vesm-35m

csubst sites \
  --alignment_file untrimmed_cds.fa.gz \
  --rooted_tree_file tree.nwk \
  --iqtree_model ECMK07_GY0K+F+R4 \
  --branch_id 23,51 \
  --vep_model vesm-35m \
  --pdb besthit
```

With `--pymol_color_by auto`, PyMOL residues are colored by VESM LLR when VESM
is enabled; lower LLR indicates a more deleterious predicted effect. VESM
currently supports `intersection` and `lineage` modes with
`--nonsyn_recode no`.

## UCSF Chimera export

If you want Chimera attribute files, run `csubst sites` with both
`--untrimmed_cds` and `--export2chimera yes`:

```bash
csubst sites \
  --alignment_file untrimmed_cds.fa.gz \
  --rooted_tree_file tree.nwk \
  --iqtree_model ECMK07_GY0K+F+R4 \
  --branch_id 23,51 \
  --untrimmed_cds untrimmed_cds.fa.gz \
  --export2chimera yes
```

This adds files such as:

- `csubst_<query>.chimera.txt`
- `csubst_<query>.fasta`

These are intended for manual structure workflows such as homology modeling plus
attribute coloring in UCSF Chimera.

## Higher-order branch sets

You can map convergence in more than two branches by passing more branch IDs to
`--branch_id` (for example `23,37,51`). The output directory and TSV columns
expand accordingly.
