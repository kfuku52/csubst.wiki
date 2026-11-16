# csubst dataset

`csubst dataset` copies bundled example datasets into the current working
directory. Use it to check an installation, reproduce wiki examples, or create
a small input set before trying a new workflow.

## Minimal command

```bash
csubst dataset --name PGK
```

Available datasets:

- `PGK`: a compact test dataset used in many basic examples
- `PEPC`: a larger example with foreground formats useful for advanced tests

## What it writes

The command writes dataset files into the current directory. FASTA files are
written as gzip-compressed files, for example:

- `alignment.fa.gz`
- `untrimmed_cds.fa.gz`
- `tree.nwk`
- `foreground.txt`

Some datasets also include additional foreground tables such as
`foreground.tsv`.

The meaning of `untrimmed_cds.fa.gz` depends on the dataset:

| Dataset | `alignment.fa.gz` | `untrimmed_cds.fa.gz` |
| --- | --- | --- |
| PGK | 33 aligned sequences | One human reference CDS for coordinate mapping |
| PEPC | 71 aligned sequences | Full-length codon alignment of the same 71 tips |

The PGK reference file cannot replace the 33-tip analysis alignment. Use a
full-length alignment covering every tree tip for VESM or 3Di; the bundled
PEPC full alignment is suitable. `--untrimmed_cds` in `sites` is a separate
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
