## CSUBST dependency

CSUBST runs on Python 3. The current CI test matrix covers Python 3.10, 3.11,
and 3.12.

When installed via `conda`/`pip`, core Python dependencies (including
`matplotlib`) are installed automatically.

External and optional tools:

- [IQ-TREE](https://iqtree.github.io/) (**Required:** version 2.0.0 or later)
- `csubst simulate` backend is bundled in CSUBST (vendored pyvolve code), so no separate pyvolve installation is required.
- [PyMOL](https://pymol.org/2/) (Optional: required for `csubst site --pdb`; open-source builds are available via [conda](https://anaconda.org/conda-forge/pymol-open-source) or [brew](https://github.com/brewsci/homebrew-bio))
- [MAFFT](https://mafft.cbrc.jp/alignment/software/) (Optional: required for `csubst site --pdb`)
- [biopython](https://biopython.org/) (Optional: required for `csubst site --pdb besthit`)
- [requests](https://pypi.org/project/requests/) (Optional: used by structure-database queries such as `--pdb besthit`)
