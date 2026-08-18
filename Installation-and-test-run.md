# Installation and test run

## Recommended installation (conda)

CSUBST requires Python 3.10 or later. Installation via Bioconda is recommended
because dependencies are resolved automatically.

```bash
conda install bioconda::csubst
```

## Alternative installation (pip)

If you install with `pip`, install IQ-TREE separately in the same environment.
See the [IQ-TREE site](https://iqtree.github.io/) for installation details.

Install the current release:

```bash
pip install csubst
```

Alternatively, install the latest source from GitHub:

```bash
pip install git+https://github.com/kfuku52/csubst
```

No separate pyvolve installation is required for `csubst simulate`.

The build metadata declares the required Python build dependencies, so a normal
PEP 517-capable `pip` installation does not require manually installing NumPy or
Cython first.

Optional features can be installed with extras:

```bash
# Open-source PyMOL support; MAFFT must be installed separately
pip install 'csubst[structure]'

# VESM-35M support
pip install 'csubst[vep]'
csubst download --resource vesm-35m
```

## Check installation

```bash
csubst -h
csubst dataset -h
csubst download -h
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
