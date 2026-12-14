# csubst dataset

`csubst dataset` copies bundled example datasets into the current working
directory. Use it to check an installation, reproduce wiki examples, or create
a small input set before trying a new workflow.

## Choose a dataset

| Dataset | What it contains | A question you can explore |
| --- | --- | --- |
| `PGK` | 33 vertebrate phosphoglycerate kinase gene sequences aligned over 417 codons | Which sites show independent changes to the same amino acid on two branches? |
| `PEPC` | 71 plant phosphoenolpyruvate carboxylase gene sequences aligned over 971 codons | Do several lineages associated with C4 photosynthesis share amino acid changes? |

Each dataset includes a rooted gene tree and a **foreground file**
identifying the lineages of interest. The sequence counts refer to
gene copies. A single species can contribute several copies.

## Minimal command

Run this in an empty directory to obtain the input files. If you already ran the
[PGK workflow](https://github.com/kfuku52/csubst/wiki/Typical-workflow), you have these files.

```bash
csubst dataset --name PGK
```

## Where PGK branch IDs 23 and 51 come from

The two columns of `foreground.txt` give a lineage label and a sequence
name. Label `1` marks one opossum gene copy
(`Monodelphis_domestica_ENSMODG00000023385`). Label `2` marks eight
sequences from placental mammals. The default search selects the branch
entering each of those two groups.

| Foreground label | Branch ID in the PGK tree | What the branch leads to |
| --- | ---: | --- |
| 1 | 23 | The single opossum sequence listed above |
| 2 | 51 | The common ancestor of the eight listed sequences, including the human and mouse copies |

After running `csubst search`, look for the two rows with `is_fg = Y` in
`csubst_search/csubst_b.tsv`. Their IDs identify the foreground pair in
`csubst_search/csubst_cb_2.tsv`. On your own tree, use
[`csubst inspect`](https://github.com/kfuku52/csubst/wiki/csubst-inspect) to find the corresponding branches.

The PEPC example uses a different labeling scheme. Its `foreground.txt`
assigns a shared label to several clades. The alternative `foreground.tsv`
defines multiple traits. See [foreground specification](https://github.com/kfuku52/csubst/wiki/Foreground-specification)
before comparing the clades.

## What it writes

The command writes a rooted tree (`tree.nwk`), a list of focal lineages
(`foreground.txt`) and two compressed FASTA files in the current directory.

The meaning of `untrimmed_cds.fa.gz` depends on the dataset:

| Dataset | `alignment.fa.gz` | `untrimmed_cds.fa.gz` |
| --- | --- | --- |
| PGK | 33 aligned sequences | One human reference CDS for coordinate mapping |
| PEPC | 71 aligned sequences | Full-length codon alignment of the same 71 tips |

Use `alignment.fa.gz` for the 33-tip PGK analysis. For VESM or 3Di,
which need a full-length alignment covering every tree tip, use the
PEPC full alignment. `--untrimmed_cds` in `sites` is a separate
reference-coordinate option.

Existing dataset files are not overwritten by default. Use a fresh directory,
or explicitly pass `--force yes` when you intend to replace them.

Bundled IQ-TREE intermediate files are copied under `csubst_iqtree/` by
default. Use `--iqtree_outdir PATH` to place them elsewhere. The bundled fits
use `ECMK07+F+R4`, so select that model in `search` to reuse them.

## Typical next steps

Run input validation:

```bash
csubst doctor \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt
```

Then run the main search:

```bash
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --iqtree_model ECMK07+F+R4
```

## Related pages

- [Installation and test run](https://github.com/kfuku52/csubst/wiki/Installation-and-test-run)
- [csubst doctor](https://github.com/kfuku52/csubst/wiki/csubst-doctor)
- [csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search)
