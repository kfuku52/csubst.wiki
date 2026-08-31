# Inspecting spurious convergence using `csubst sites`

This page keeps the historical URL, but the current command is `csubst sites`
(`csubst site` remains a legacy alias).

Typical spurious-convergence cases can be examined through the summary PDF
written by `csubst sites`:

- `csubst.pdf`
- `csubst.<PDB_ID>.pdf` when `--pdb` is used

These file names use the default `csubst` prefix and are inside the selected
job directory, for example `csubst_sites/csubst.branch_id23,51/`.

For a general guide to current `csubst sites` outputs, see:
[Interpreting output files of `csubst sites`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site)

## Reliable pattern

<img width="659" alt="image" src="https://github.com/kfuku52/csubst/assets/19270515/106c8ca4-3f04-40f5-8fb8-4c6cda11fcda">

## Spurious case 1: Unnaturally localized convergent/divergent substitutions

This pattern often appears in misaligned sequences, including cases where
splicing variants are represented inconsistently among species. In these
examples, the near-complete absence of synonymous convergence (the gray bars in
the summary PDF) makes it difficult for even *ω<sub>C</sub>* to suppress the
false signal completely.

For background, see Supplementary Text 12 in
[Fukushima & Pollock (2023)](https://www.nature.com/articles/s41559-022-01932-7).

<img width="657" alt="image" src="https://github.com/kfuku52/csubst/assets/19270515/1e5e1e99-d04e-49af-9d10-fd001f29f671">

<img width="659" alt="image" src="https://github.com/kfuku52/csubst/assets/19270515/f967ece5-2112-4436-8633-345b5682ad28">
