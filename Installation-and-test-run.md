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
csubst analyze -h
csubst simulate -h
```

If help text is printed, installation is working.

## Test run (bundled PGK dataset)

CSUBST ships with example datasets. The following commands should finish in a
few minutes and produce analysis output files (for example `csubst_cb_*.tsv`).

```bash
# Generate a test dataset
csubst dataset --name PGK

# Run csubst analyze
csubst analyze \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt
```

`csubst dataset` now writes bundled FASTA files as gzip-compressed files
(`alignment.fa.gz`, `untrimmed_cds.fa.gz`). CSUBST accepts both plain
`.fa/.fasta` and compressed `.fa.gz/.fasta.gz` inputs.

For usage details and output interpretation, see the
[CSUBST Wiki](https://github.com/kfuku52/csubst/wiki).
