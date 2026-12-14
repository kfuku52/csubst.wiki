# Installation and test run

A basic convergence analysis uses CSUBST to compare branches of a
gene tree and IQ-TREE to fit a model of sequence evolution. The
[example at the end of this page](https://github.com/kfuku52/csubst/wiki/Installation-and-test-run#test-run-bundled-pgk-dataset)
includes a small alignment, a rooted tree and a saved model fit so
you can check the installation before preparing your own data.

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
# VESM-35M support
python -m pip install "csubst[vep] @ git+https://github.com/kfuku52/csubst"
csubst download --resource vesm-35m

# 3Di prediction (ESM3Di-35M is the default backend)
python -m pip install "csubst[3di] @ git+https://github.com/kfuku52/csubst"
csubst download --resource esm3di-35m
```

## Structure mapping

Structure mapping uses the PyMOL Python module and the MAFFT executable. The
`structure` extra installs `pymol-open-source` from PyPI. Wheels are available
for CPython 3.10–3.14 on macOS (ARM64 and x86-64), Windows x86-64, and Linux x86-64
with glibc 2.35 or later. Install MAFFT separately when using this route.
See the PyPI release files for the wheel tags and minimum macOS versions
([3.2.0a0](https://pypi.org/project/pymol-open-source/3.2.0a0/#files),
[3.2.0a0.post5859](https://pypi.org/project/pymol-open-source/3.2.0a0.post5859/#files)).

```bash
python -m pip install "csubst[structure] @ git+https://github.com/kfuku52/csubst"
python -c "from pymol import cmd; print(cmd.get_version()[0])"
```

On RHEL 8 x86-64 (glibc 2.28), install base CSUBST and run
`python -m pip install pymol-open-source-whl` in the same environment, because the
`pymol-open-source` wheels used by the `structure` extra require glibc 2.35 or
newer on Linux x86-64.

Use conda-forge for PyMOL if the PyPI wheel is unavailable or fails to load.
For example, the macOS ARM64 wheel installed on Python 3.13 but failed to load
`libpng16.16.dylib` in a clean environment. Activate a conda environment before
running these commands. Use a fresh environment if the PyPI wheel failed to load,
and use the base CSUBST install command so pip resolves only the core dependencies.
[conda-forge PyMOL builds](https://anaconda.org/conda-forge/pymol-open-source)

On macOS and Linux, install both tools together where conda-forge provides builds.

```bash
conda install conda-forge::pymol-open-source conda-forge::mafft
python -m pip install git+https://github.com/kfuku52/csubst
python -c "from pymol import cmd; print(cmd.get_version()[0])"
mafft --version
```

The base CSUBST install command is needed for a new environment. If CSUBST is
already installed there, add PyMOL and MAFFT and run the version checks.
On Windows, you can install PyMOL with `conda install conda-forge::pymol-open-source`
and obtain MAFFT separately. The Linux commands above also apply inside a Linux
environment under WSL. [MAFFT for Windows](https://mafft.cbrc.jp/alignment/software/windows.html)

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

The [phosphoglycerate kinase (PGK) example](https://github.com/kfuku52/csubst/wiki/csubst-dataset)
contains 33 vertebrate sequences aligned over 417 codons. The search
compares pairs of branches to find sites where both independently
acquired the same amino acid. The supplied foreground file marks
one pair of particular interest.

Start in an empty working directory. The example selects `ECMK07+F+R4`
to reuse the saved IQ-TREE fit and writes results into `csubst_search/`.

```bash
# Generate a test dataset
csubst dataset --name PGK

# Run csubst search
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --iqtree_model ECMK07+F+R4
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
