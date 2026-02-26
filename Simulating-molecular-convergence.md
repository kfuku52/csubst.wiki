**CSUBST** can simulate codon evolution along the rooted tree in `--rooted_tree_file` with convergence in the taxa specified by `--foreground`. Parameters such as codon frequencies are estimated from `--alignment_file`.

`csubst simulate` now works out-of-the-box (no separate pyvolve installation is required).

## Usage
```
# Obtain a dataset
csubst dataset --name PGK

# Run csubst simulate
csubst simulate \
--alignment_file alignment.fa.gz \
--rooted_tree_file tree.nwk \
--foreground foreground.txt \
--num_simulated_site 500 \
--percent_convergent_site 20 \
--percent_biased_sub 90 \
--background_omega 0.2 \
--foreground_omega 5 \
--foreground_scaling_factor 2 \
--convergent_amino_acids random1 \
--export_true_asr yes \
--true_asr_prefix simulate_true_asr

# Run csubst analyze
csubst analyze \
--alignment_file simulate.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt

# Analyze with simulation truth-ASR files (optional)
csubst analyze \
--alignment_file simulate.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt \
--iqtree_state simulate_true_asr.state \
--iqtree_treefile simulate_true_asr.treefile \
--iqtree_rate simulate_true_asr.rate \
--iqtree_iqtree simulate_true_asr.iqtree \
--iqtree_log simulate_true_asr.log
```

## Input tree (`tree.nwk`, foreground lineages in color)
<img width="446" alt="image" src="https://user-images.githubusercontent.com/19270515/159277502-88d6a439-37b2-438a-801e-b3ee55a54555.png">

## Input alignment (`alignment.fa.gz`)
<img width="1310" alt="image" src="https://user-images.githubusercontent.com/19270515/159277860-1c1688b7-b5aa-4b9e-9dbc-059d438ea3e6.png">

## Simulated alignment (`simulate.fa`)
<img width="1310" alt="image" src="https://user-images.githubusercontent.com/19270515/159281860-f6b7e8ba-2860-4e9f-8d7b-305a5378b6ac.png">

## True-ASR export files (default: enabled)

When `--export_true_asr yes` (default), `csubst simulate` also writes:

- `simulate_true_asr.state`
- `simulate_true_asr.treefile`
- `simulate_true_asr.rate`
- `simulate_true_asr.iqtree`
- `simulate_true_asr.log`
- `simulate_true_asr.anc.fa`

These files are IQ-TREE-compatible and can be passed to `csubst analyze` via `--iqtree_*`.

## How to compare estimated ASR vs truth ASR

1. Run `csubst simulate` (default `--export_true_asr yes`) to produce `simulate.fa` and `simulate_true_asr.*`.
2. Run standard `csubst analyze` on `simulate.fa` (estimated ASR path).
3. Run `csubst analyze` again on `simulate.fa` but pass `simulate_true_asr.*` via `--iqtree_state/--iqtree_treefile/--iqtree_rate/--iqtree_iqtree/--iqtree_log` (truth ASR path).
4. Compare `csubst_cb_2.tsv` outputs (e.g., `omegaCany2any`, `omegaCany2dif`, `omegaCany2spe`, and `_nocalib` columns).

## PEPC truth-vs-estimated ASR scatterplots (log10)

The figure below is a PEPC simulation benchmark (3x2 panels):

- top row: calibrated `omegaCany2any`, `omegaCany2dif`, `omegaCany2spe`
- bottom row: corresponding `_nocalib` metrics
- red points: `OCN >= 1.0`, blue points: `OCN < 1.0`

![PEPC omegaC truth-vs-estimated scatterplots (log10)](https://raw.githubusercontent.com/kfuku52/csubst/master/reports/issue93_truth_asr_vs_estimated_asr/pepc/omegaC_truth_vs_estimated_scatter_log10_panel_3x2_ocn_ge1_color.png)

Interpretation:

- Calibrated metrics show moderate truth-vs-estimated agreement in log space.
- `_nocalib` metrics show weaker agreement than calibrated metrics.
- `OCN >= 1.0` combinations are sparse, so most points are low-OCN comparisons.

Related artifacts:

- Summary TSV: [`omegaC_truth_vs_estimated_log10_panel_3x2_ocn_ge1_color_summary.tsv`](https://raw.githubusercontent.com/kfuku52/csubst/master/reports/issue93_truth_asr_vs_estimated_asr/pepc/omegaC_truth_vs_estimated_log10_panel_3x2_ocn_ge1_color_summary.tsv)
- Runtime / RAM TSV: [`runtime_peak_ram.tsv`](https://raw.githubusercontent.com/kfuku52/csubst/master/reports/issue93_truth_asr_vs_estimated_asr/pepc/runtime_peak_ram.tsv)
- Validation issue: [Issue #94](https://github.com/kfuku52/csubst/issues/94)

## Convergence metrics in the foreground branches (`csubst_cb_2.tsv`, `is_fg=="Y"`)

| branch_id_1 | branch_id_2 | dist_bl | dist_node_num | branch_num_fg | branch_num_mg | is_fg | is_mf | is_mg | omegaCany2any | omegaCany2dif | omegaCany2spe | omegaCdif2any | omegaCdif2dif | omegaCdif2spe | omegaCspe2any | omegaCspe2dif | omegaCspe2spe | dNCany2any | dNCany2dif | dNCany2spe | dNCdif2any | dNCdif2dif | dNCdif2spe | dNCspe2any | dNCspe2dif | dNCspe2spe | dSCany2any | dSCany2dif | dSCany2spe | dSCdif2any | dSCdif2dif | dSCdif2spe | dSCspe2any | dSCspe2dif | dSCspe2spe | OCNCoD | OCSCoD | OCN_linreg_residual | OCS_linreg_residual | N_sub_1 | N_sub_2 | S_sub_1 | S_sub_2 | OCNany2any | OCNany2dif | OCNany2spe | OCNdif2any | OCNdif2dif | OCNdif2spe | OCNspe2any | OCNspe2dif | OCNspe2spe | OCSany2any | OCSany2dif | OCSany2spe | OCSdif2any | OCSdif2dif | OCSdif2spe | OCSspe2any | OCSspe2dif | OCSspe2spe | ECNany2any | ECNany2dif | ECNany2spe | ECNdif2any | ECNdif2dif | ECNdif2spe | ECNspe2any | ECNspe2dif | ECNspe2spe | ECSany2any | ECSany2dif | ECSany2spe | ECSdif2any | ECSdif2dif | ECSdif2spe | ECSspe2any | ECSspe2dif | ECSspe2spe | omegaCany2any_nocalib | omegaCany2dif_nocalib | omegaCany2spe_nocalib | omegaCdif2any_nocalib | omegaCdif2dif_nocalib | omegaCdif2spe_nocalib | omegaCspe2any_nocalib | omegaCspe2dif_nocalib | omegaCspe2spe_nocalib | dSCany2any_nocalib | dSCany2dif_nocalib | dSCany2spe_nocalib | dSCdif2any_nocalib | dSCdif2dif_nocalib | dSCdif2spe_nocalib | dSCspe2any_nocalib | dSCspe2dif_nocalib | dSCspe2spe_nocalib |
|-------------|-------------|---------|---------------|---------------|---------------|-------|-------|-------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|--------|--------|---------------------|---------------------|---------|---------|---------|---------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|
| 23          | 51          | 0.2401  | 3             | 2             | 0             | Y     | N     | N     | 3.4578        | 0.6969        | 16.3401       | 0.0142        | 0.0079        | 0.0749        | 3.1927        | 0.6205        | 16.5251       | 1.8066     | 0.2742     | 11.1925    | 0.0046     | 0.0023     | 0.0525     | 1.8648     | 0.2839     | 11.3081    | 0.5225     | 0.3934     | 0.685      | 0.3269     | 0.2958     | 0.7005     | 0.5841     | 0.4576     | 0.6843     | 6.6654 | 1.3832 | 2.0511              | 0.2593              | 35.1459 | 18.9781 | 53.1318 | 28.9765 | 5.9268     | 0.7732     | 5.1536     | 0.0005     | 0.0002     | 0.0002     | 5.9264     | 0.773      | 5.1534     | 2.3182     | 0.9727     | 1.3455     | 0.3475     | 0.2903     | 0.0572     | 1.9707     | 0.6824     | 1.2883     | 3.2807     | 2.8203     | 0.4605     | 0.1028     | 0.098      | 0.0047     | 3.178      | 2.7222     | 0.4557     | 4.4371     | 2.4729     | 1.9643     | 1.0632     | 0.9815     | 0.0817     | 3.3739     | 1.4913     | 1.8826     | 3.4578                | 0.6969                | 16.3401               | 0.0142                | 0.0079                | 0.0749                | 3.1927                | 0.6205                | 16.5251               | 0.5225             | 0.3934             | 0.685              | 0.3269             | 0.2958             | 0.7005             | 0.5841             | 0.4576             | 0.6843             |
