## CSUBST dependencies

CSUBST runs on Python 3. When installed via `conda` or `pip`, core Python
dependencies are installed automatically. Bioconda also installs external tools
such as IQ-TREE in the same environment.

### External tools

- [IQ-TREE](https://iqtree.github.io/) (required: version 2.0.0 or later)
- [PyMOL](https://pymol.org/2/) (optional: required for `csubst sites --pdb`; open-source builds are available via [conda](https://anaconda.org/conda-forge/pymol-open-source) or [brew](https://github.com/brewsci/homebrew-bio))
- [MAFFT](https://mafft.cbrc.jp/alignment/software/) (optional: required for `csubst sites --pdb`)
- [biopython](https://biopython.org/) (optional: required for `csubst sites --pdb besthit`)
- [requests](https://pypi.org/project/requests/) (optional: used by structure-database queries such as `--pdb besthit`)

### Notes

- `csubst simulate` is bundled with vendored [pyvolve](https://github.com/sjspielman/pyvolve) code, so no separate pyvolve installation is required.
- The wiki uses the current command names `search` and `sites`; `analyze` and `site` remain legacy aliases.
