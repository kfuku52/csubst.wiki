## CSUBST dependency

CSUBST runs on Python 3. When installed via `conda`/`pip`, core Python dependencies are installed automatically. `conda` installs other dependencies including IQ-TREE.

### External tools
- [IQ-TREE](https://iqtree.github.io/) (**Required:** version 2.0.0 or later)
- [PyMOL](https://pymol.org/2/) (Optional: required for `csubst site --pdb`; open-source builds are available via [conda](https://anaconda.org/conda-forge/pymol-open-source) or [brew](https://github.com/brewsci/homebrew-bio))
- [MAFFT](https://mafft.cbrc.jp/alignment/software/) (Optional: required for `csubst site --pdb`)
- [biopython](https://biopython.org/) (Optional: required for `csubst site --pdb besthit`)
- [requests](https://pypi.org/project/requests/) (Optional: used by structure-database queries such as `--pdb besthit`)

### Note
- `csubst simulate` backend is bundled in CSUBST (vendored [pyvolve](https://github.com/sjspielman/pyvolve) code), so no separate pyvolve installation is required.
