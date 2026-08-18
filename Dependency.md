# CSUBST dependencies

CSUBST requires Python 3.10 or later. When installed via `conda` or `pip`, core
Python dependencies such as NumPy, SciPy, pandas, matplotlib, ETE, requests, and
defusedxml are installed automatically. Bioconda also installs external tools
such as IQ-TREE in the same environment.

### External tools

- [IQ-TREE](https://iqtree.github.io/) (required: version 2.0.0 or later)
- [PyMOL](https://pymol.org/2/) (optional: required for `csubst sites --pdb`; open-source builds are available via [conda](https://anaconda.org/conda-forge/pymol-open-source) or [brew](https://github.com/brewsci/homebrew-bio))
- [MAFFT](https://mafft.cbrc.jp/alignment/software/) (optional: required for `csubst sites --pdb`)

Biopython is not required by the current structure-search implementation.
`requests` is a core dependency and is installed with CSUBST.

### Optional Python extras

- Structure mapping: `pip install 'csubst[structure]'` installs the supported
  open-source PyMOL package. MAFFT must still be installed separately.
- VESM-35M scoring: `pip install 'csubst[vep]'` installs
  `huggingface-hub`, `sentencepiece`, PyTorch, and Transformers. Then run
  `csubst download --resource vesm-35m` to prepare the pinned model files.

### Notes

- `csubst simulate` is bundled with vendored [pyvolve](https://github.com/sjspielman/pyvolve) code, so no separate pyvolve installation is required.
- `csubst download --resource prostt5` prepares the optional ProstT5 resource
  used by 3Di workflows; `--resource all` prepares ProstT5 and VESM-35M.
- The wiki uses the current command names `search` and `sites`; `analyze` and `site` remain legacy aliases.
