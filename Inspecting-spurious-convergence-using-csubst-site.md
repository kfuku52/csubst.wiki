# Inspecting spurious convergence using `csubst sites`

If an alignment places unrelated residues in the same column,
substitutions on different branches can appear to converge. Before
interpreting a high [convergence ratio](https://github.com/kfuku52/csubst/wiki/Interpreting-extreme-omegaC-values),
check which sites contribute to it and whether they align reliably.

Select the branches of interest from `csubst_cb_2.tsv` and run
[`csubst sites`](https://github.com/kfuku52/csubst/wiki/csubst-sites). Open the summary PDF in the
directory for that branch pair.

- `csubst.pdf`
- `csubst.<PDB_ID>.pdf` when `--pdb` is used

For branches 23 and 51 in the [phosphoglycerate kinase example](https://github.com/kfuku52/csubst/wiki/csubst-dataset),
the default directory is `csubst_sites/csubst.branch_id23,51/`.
See the [site output guide](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site)
to match the bars in the plot to codons in the alignment.

## A reference pattern for comparison

<img width="659" alt="image" src="https://github.com/kfuku52/csubst/assets/19270515/106c8ca4-3f04-40f5-8fb8-4c6cda11fcda">

## A suspicious cluster of convergent and divergent changes

This pattern often appears in misaligned sequences, including cases where
splicing variants are represented inconsistently among species. In these
examples, the near-complete absence of synonymous convergence (the gray bars in
the summary PDF) makes it difficult for even *ω<sub>C</sub>* to suppress the
false signal completely.

For background, see Supplementary Text 12 in
[Fukushima & Pollock (2023)](https://www.nature.com/articles/s41559-022-01932-7).

<img width="657" alt="image" src="https://github.com/kfuku52/csubst/assets/19270515/1e5e1e99-d04e-49af-9d10-fd001f29f671">

<img width="659" alt="image" src="https://github.com/kfuku52/csubst/assets/19270515/f967ece5-2112-4436-8633-345b5682ad28">
