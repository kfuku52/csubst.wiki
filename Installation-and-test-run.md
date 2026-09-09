# Installation and test run

## Recommended installation (conda)

Bioconda is convenient because it also installs IQ-TREE, but its published
builds can lag behind the GitHub source in features and supported Python versions.

```bash
conda install bioconda::csubst
```

Check the [GitHub releases](https://github.com/kfuku52/csubst/releases),
[Bioconda package metadata](https://api.anaconda.org/package/bioconda/csubst),
and [recipe](https://github.com/bioconda/bioconda-recipes/blob/master/recipes/csubst/meta.yaml)
for current availability. Use the GitHub source route below when a documented
feature or a compatible Python build is not yet available through Bioconda.
Source requirements are maintained in
[the package metadata](https://github.com/kfuku52/csubst/blob/master/pyproject.toml).
The version on `master` and a packaged release are not necessarily the same;
see the [release policy](https://github.com/kfuku52/csubst/blob/master/RELEASING.md).

## Alternative installation (pip)

If you install with `pip`, install IQ-TREE separately in the same environment
and make a C compiler available for the native extensions.
See the [IQ-TREE site](https://iqtree.github.io/) for installation details.

Install the current source from GitHub. CSUBST is not currently published on
PyPI, so the source URL is required:

```bash
python -m pip install git+https://github.com/kfuku52/csubst
```

To install a particular release rather than the moving `master` branch, append
`@` followed by its tag from the [release list](https://github.com/kfuku52/csubst/releases)
to the GitHub URL. Check the installed version with `csubst --version`.

No separate pyvolve installation is required for `csubst simulate`.

The build metadata declares the required Python build dependencies, so a normal
PEP 517-capable `pip` installation does not require manually installing NumPy or
Cython first.

Optional features can be installed with extras:

```bash
# Open-source PyMOL support; MAFFT must be installed separately
python -m pip install "csubst[structure] @ git+https://github.com/kfuku52/csubst"

# VESM-35M support
python -m pip install "csubst[vep] @ git+https://github.com/kfuku52/csubst"
csubst download --resource vesm-35m

# 3Di prediction (ESM3Di-35M is the default backend)
python -m pip install "csubst[3di] @ git+https://github.com/kfuku52/csubst"
csubst download --resource esm3di-35m
```

## Check installation

```bash
csubst -h
csubst dataset -h
csubst download -h
csubst doctor -h
csubst search -h
csubst scan -h
csubst inspect -h
csubst sites -h
csubst simulate -h
csubst benchmark -h
csubst benchmark-plot -h
```

Legacy aliases `csubst analyze -h` and `csubst site -h` are still accepted, but
the wiki uses the current command names `search` and `sites`.

## Test run (bundled PGK dataset)

CSUBST ships with example datasets. Start in an empty working directory. The following commands should finish in a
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

The default `--output_prefix` is `csubst`; search appends an underscore before
the output kind. Examples:

- `csubst_search/csubst_cb_2.tsv`
- `csubst_search/csubst_cb_stats.tsv`
- `csubst_search/csubst_b.tsv`

`csubst dataset` writes bundled FASTA files as gzip-compressed files
(`alignment.fa.gz`, `untrimmed_cds.fa.gz`). CSUBST accepts both plain
`.fa/.fasta` and compressed `.fa.gz/.fasta.gz` inputs.

For usage details and output interpretation, see the
[CSUBST Wiki](https://github.com/kfuku52/csubst/wiki), especially the
[command-specific pages](https://github.com/kfuku52/csubst/wiki#csubst-commands).
For input validation, scanning, and site inspection in one sequence, see the
[typical workflow](https://github.com/kfuku52/csubst/wiki/Typical-workflow).
