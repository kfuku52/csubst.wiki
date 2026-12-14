# CSUBST dependencies

For a basic analysis, install CSUBST and IQ-TREE in the same
environment. Bioconda installs both. If you install CSUBST with `pip`,
install IQ-TREE separately. Structure mapping, local sequence searches
and protein prediction require additional tools listed below.

Both installation routes include the core Python packages NumPy,
SciPy, pandas, matplotlib, ETE, requests and defusedxml. See the
[package metadata](https://github.com/kfuku52/csubst/blob/master/pyproject.toml)
for Python requirements and the [installation guide](https://github.com/kfuku52/csubst/wiki/Installation-and-test-run)
for available builds.

### External tools

- [IQ-TREE](https://iqtree.github.io/) (required: version 2.0.0 or later)
- [PyMOL](https://pymol.org/2/) (optional: required for `csubst sites --pdb`; open-source builds are available via [conda](https://anaconda.org/conda-forge/pymol-open-source) or [brew](https://github.com/brewsci/homebrew-bio))
- [MAFFT](https://mafft.cbrc.jp/alignment/software/) (optional: required for `csubst sites --pdb`)
- [BLAST+](https://blast.ncbi.nlm.nih.gov/doc/blast-help/downloadblastdata.html) (optional for `--database_search local` with a UniProt-based provider)
- [MMseqs2](https://github.com/soedinglab/MMseqs2) (optional for `--database_search local` with the PDB provider)

Local similarity searches use prebuilt protein databases supplied through
`--blastp_db` and `--mmseqs_db`. See
[local sequence searches](https://github.com/kfuku52/csubst/wiki/Mapping-convergent-substitutions-on-protein-structures#local-sequence-searches).

Biopython is not required by the current structure-search implementation.
`requests` is a core dependency and is installed with CSUBST.

### Optional Python extras

- Structure mapping uses the `structure` extra for PyMOL where a compatible
  PyPI wheel is available. See the
  [PyMOL and MAFFT installation steps](https://github.com/kfuku52/csubst/wiki/Installation-and-test-run#structure-mapping).
- VESM-35M scoring: `python -m pip install "csubst[vep] @ git+https://github.com/kfuku52/csubst"` installs
  `huggingface-hub`, `sentencepiece`, PyTorch, and Transformers. Then run
  `csubst download --resource vesm-35m` to prepare the pinned model files.
- 3Di predictors: `python -m pip install "csubst[3di] @ git+https://github.com/kfuku52/csubst"`
  installs PyTorch >=2.6, Transformers, PEFT, SentencePiece, protobuf, and
  huggingface-hub. See [Structural alphabet predictors](https://github.com/kfuku52/csubst/wiki/Structural-alphabet-predictors)
  for ESM3Di-35M (the default), ProstT5-CNN, and ProstT5.

### Notes

- `csubst simulate` is bundled with vendored [pyvolve](https://github.com/sjspielman/pyvolve) code, so no separate pyvolve installation is required.
- CSUBST exposes FASTA sequence input/output for that backend, not the other
  Pyvolve formats such as PHYLIP or NEXUS.
- `csubst download --resource prostt5` prepares the optional ProstT5 resource
  used by 3Di workflows; `--resource all` prepares ProstT5, ProstT5-CNN,
  ESM3Di-35M, and VESM-35M.
- Model cache locations and resource-specific validation are explained in
  [csubst download](https://github.com/kfuku52/csubst/wiki/csubst-download).
- The wiki uses the current command names `search` and `sites`; `analyze` and `site` remain legacy aliases.
