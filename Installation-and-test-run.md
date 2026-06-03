# Installation and test run

## Recommended installation (conda)

CSUBST runs on Python 3. Installation via Bioconda is recommended because
dependencies are resolved automatically.

```bash
conda install bioconda::csubst
```

## Alternative installation (pip)

If you install with `pip`, install IQ-TREE separately in the same environment.
See the [IQ-TREE site](https://iqtree.github.io/) for installation details.

```bash
# NumPy and Cython should be available before csubst installation
pip install numpy cython
pip install git+https://github.com/kfuku52/csubst

# No separate pyvolve install is required for `csubst simulate`.
```

## Check installation

```bash
csubst -h
csubst dataset -h
csubst doctor -h
csubst search -h
csubst inspect -h
csubst sites -h
csubst simulate -h
csubst benchmark -h
csubst benchmark-plot -h
```

Legacy aliases `csubst analyze -h` and `csubst site -h` are still accepted, but
the wiki uses the current command names `search` and `sites`.

## Test run (bundled PGK dataset)

CSUBST ships with example datasets. The following commands should finish in a
few minutes and write the main search outputs into `csubst_search/`.

```bash
# Generate a test dataset
csubst dataset --name PGK

# Run csubst search
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt
```

Main search outputs are written with the default prefix `csubst_`, for example:

- `csubst_search/csubst_cb_2.tsv`
- `csubst_search/csubst_cb_stats.tsv`
- `csubst_search/csubst_b.tsv`

`csubst dataset` writes bundled FASTA files as gzip-compressed files
(`alignment.fa.gz`, `untrimmed_cds.fa.gz`). CSUBST accepts both plain
`.fa/.fasta` and compressed `.fa.gz/.fasta.gz` inputs.

For usage details and output interpretation, see the
[CSUBST Wiki](https://github.com/kfuku52/csubst/wiki), especially the
[command-specific pages](https://github.com/kfuku52/csubst/wiki#csubst-commands).
