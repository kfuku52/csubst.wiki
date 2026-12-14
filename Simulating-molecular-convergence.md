# Simulating molecular convergence

A simulation lets you check whether your analysis recovers convergence
when you know which branches evolved under a shared preference for
particular amino acids. [`csubst simulate`](https://github.com/kfuku52/csubst/wiki/csubst-simulate)
generates coding sequences along a rooted tree and records the
ancestral states that produced them. You can then compare those states
with ones inferred from the simulated tip sequences.

The examples use `--foreground` to choose the lineages under convergent
pressure. CSUBST includes the simulation software, so a separate
Pyvolve installation is unnecessary.

## Current defaults

If you do not override output settings, `csubst simulate` writes into
`csubst_simulate/` with prefix `csubst_`, for example:

- `csubst_simulate/csubst.fa`
- `csubst_simulate/csubst_true_asr.state`
- `csubst_simulate/csubst_true_asr.treefile`

If you prefer historical file names such as `simulate.fa`, set
`--output_prefix simulate` explicitly.

## Example run with explicit file names

Start in an empty directory. This example uses the rooted tree and
[foreground lineages of the phosphoglycerate kinase (PGK) dataset](https://github.com/kfuku52/csubst/wiki/csubst-dataset).
The new alignment has 500 codons. The simulation applies convergent
pressure at 20% of the sites on the selected branches.

```bash
# Obtain a dataset
csubst dataset --name PGK

# Run csubst simulate
csubst simulate \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --num_simulated_site 500 \
  --percent_foreground_sites 20 \
  --target_bias_strength 90 \
  --background_omega 0.2 \
  --foreground_omega 5 \
  --foreground_branch_length_scale 2 \
  --target_amino_acids random1 \
  --simulate_eq_freq auto \
  --simulate_asrv no \
  --export_true_asr yes \
  --outdir sim_run \
  --output_prefix simulate \
  --true_asr_prefix simulate_true_asr

# Run csubst search on the simulated alignment
csubst search \
  --alignment_file sim_run/simulate.fa \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --outdir search_estimated

# Re-run search with the truth-ASR bundle
csubst search \
  --alignment_file sim_run/simulate.fa \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --substitution_posterior marginal \
  --iqtree_state sim_run/simulate_true_asr.state \
  --iqtree_treefile sim_run/simulate_true_asr.treefile \
  --iqtree_rate sim_run/simulate_true_asr.rate \
  --iqtree_iqtree sim_run/simulate_true_asr.iqtree \
  --iqtree_log sim_run/simulate_true_asr.log \
  --outdir search_truth
```

## Important simulation options

- `--simulate_asrv no|file|mixture`
- `--simulate_eq_freq auto|iqtree|alignment`
- `--export_true_asr yes|no`
- `--true_asr_prefix PATH_PREFIX`
- `--simulate_seed INT`

Behavior notes:

- `--simulate_asrv file` reuses site rates parsed from the IQ-TREE `.rate` file
- `--simulate_eq_freq auto` prefers parsed IQ-TREE equilibrium frequencies and
  falls back to alignment-derived frequencies
- a relative `--true_asr_prefix` is always resolved under `--outdir`; use only
  `simulate_true_asr`, not `sim_run/simulate_true_asr`, with `--outdir sim_run`
- an absolute `--true_asr_prefix` is used as written

## Simulated outputs

Main simulation outputs:

- simulated alignment FASTA (`<prefix>.fa`)
- branch-category tree plot (`<prefix>_branch_id.pdf` and related variants)
- optional custom-frequency helper file (`<prefix>_custom_matrix_frequencies.txt`)

When `--export_true_asr yes` (default), the true-ASR bundle also includes:

- `<true_asr_prefix>.state`
- `<true_asr_prefix>.treefile`
- `<true_asr_prefix>.rate`
- `<true_asr_prefix>.iqtree`
- `<true_asr_prefix>.log`
- `<true_asr_prefix>.anc.fa`

These files are IQ-TREE-compatible and can be passed directly to
`csubst search` via the `--iqtree_*` options.

## Comparing estimated ASR vs truth ASR

Recommended workflow:

1. run `csubst simulate`
2. run standard `csubst search` on the simulated alignment
3. run `csubst search --substitution_posterior marginal` with the true-ASR bundle so the exported internal states are used
4. compare `csubst_cb_2.tsv` or higher-arity `csubst_cb_K.tsv`

The example uses separate `search_estimated/` and `search_truth/` output
directories so both results remain available for comparison.

Useful columns to compare include:

- `omegaCany2any`
- `omegaCany2dif`
- `omegaCany2spe`
- corresponding `*_nocalib` columns when dS calibration is enabled

## Example benchmark figure

This separate benchmark uses the plant phosphoenolpyruvate carboxylase
(PEPC) tree. Each plot compares ω<sub>C</sub> calculated from the
known simulated ancestors with ω<sub>C</sub> calculated from inferred
ancestors. Both axes use a base-10 logarithmic scale.

![PEPC omegaC truth-vs-estimated scatterplots (log10)](https://raw.githubusercontent.com/kfuku52/csubst/master/reports/issue93_truth_asr_vs_estimated_asr/pepc/omegaC_truth_vs_estimated_scatter_log10_panel_3x2_ocn_ge1_color.png)

Related artifacts:

- Summary TSV: [`omegaC_truth_vs_estimated_log10_panel_3x2_ocn_ge1_color_summary.tsv`](https://raw.githubusercontent.com/kfuku52/csubst/master/reports/issue93_truth_asr_vs_estimated_asr/pepc/omegaC_truth_vs_estimated_log10_panel_3x2_ocn_ge1_color_summary.tsv)
- Runtime / RAM TSV: [`runtime_peak_ram.tsv`](https://raw.githubusercontent.com/kfuku52/csubst/master/reports/issue93_truth_asr_vs_estimated_asr/pepc/runtime_peak_ram.tsv)
- Validation issue: [Issue #94](https://github.com/kfuku52/csubst/issues/94)
