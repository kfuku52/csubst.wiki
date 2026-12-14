# csubst simulate

Use `csubst simulate` to generate coding sequences under a known
evolutionary scenario. Provide a rooted tree and identify the branches
that should experience a shared preference for particular amino acids.
You can save the simulated ancestral sequences alongside the tip
alignment and [test how well a search recovers the changes](https://github.com/kfuku52/csubst/wiki/Simulating-molecular-convergence).

## Minimal command

The following example simulates 500 codons. At 20% of the sites, the
foreground branches share a randomly chosen target amino acid for
that site.

```bash
csubst simulate \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --num_simulated_site 500 \
  --percent_foreground_sites 20 \
  --target_amino_acids random1
```

## When to use it

Use `csubst simulate` when you want to:

- generate positive-control alignments with known convergent pressure
- compare estimated ancestral states against true simulated states
- test how search settings behave under controlled branch and site scenarios
- build benchmark datasets for method validation

## Common options

- `--simulate_scenario NAME`
- `--num_simulated_site`
- `--percent_foreground_sites`
- `--target_amino_acids`
- `--target_bias_strength`
- `--background_omega`
- `--foreground_omega`
- `--foreground_branch_length_scale`
- `--simulate_asrv no|file|mixture`
- `--simulate_eq_freq auto|iqtree|alignment`
- `--export_true_asr yes|no`
- `--export_expected_omegaC yes|no`
- `--simulate_seed`

The two rate ratios set the sum of nonsynonymous entries in Q divided by the
sum of synonymous entries, with equal weight for each source codon.
`--percent_foreground_sites` selects sites that use the foreground process.
The observed fraction of convergent sites depends on the simulated sequences.

For common options, run `csubst simulate -h`. To include advanced options, run:

```bash
csubst simulate --help-advanced
```

## Evaluation presets

Presets include `baseline`, `biased`, `rate_mixture`, `ecmk07`, and the
distance experiment's `epistasis_neutral`, `epistasis_shared`, and
`epistasis_inverse`. Explicit options override the preset. With
`epistasis_inverse`, the shared preference decreases as
`1 / (1 + d / d0)` with distance between focal branch parents.

```bash
csubst simulate --alignment_file alignment.fa --rooted_tree_file tree.nwk \
  --simulate_scenario epistasis_inverse --simulate_seed 1013
```

The presets write the generating-Q expected-count table by default.
The epistasis scenarios select terminal branches from `--foreground` or
sample up to 24 evenly spaced tips. See the [preset reference](https://github.com/kfuku52/csubst/blob/master/docs/SIMULATE_SCENARIOS.md)
for all names and parameters.

## Output files

By default, `csubst simulate` writes into `csubst_simulate/` with prefix
`csubst_`. Common outputs include:

- `csubst.fa`
- `csubst_branch_id.pdf`
- `csubst_true_asr.state`
- `csubst_true_asr.treefile`
- `csubst_true_asr.rate`
- `csubst_true_asr.iqtree`
- `csubst_true_asr.log`
- `csubst_true_asr.anc.fa`

With `--export_expected_omegaC yes`, `simulate` also writes
`csubst_expected_omega.tsv`. The table gives expected N and S convergence counts
under the actual simulation and under background Q on the focal branches,
plus their `omegaCany2spe_expected` ratio and the distance between branch
parents (`dist_bl`, also available as `dist_parent_bl`). Zero background or foreground omega allows
synonymous-only evolution on the affected branches. With true-ASR export enabled, it also
contains the realized N and S counts and their ratio using the same background
denominators. See [the method and output columns](https://github.com/kfuku52/csubst/blob/master/docs/SIMULATE_EXPECTED_OMEGA.md).

With `--simulate_asrv file`, IQ-TREE's posterior mean `Rate` is preferred
when the file also contains `C_Rate`. A zero site rate preserves the root
codon at every node. The true-ASR tree records baseline lengths after
`--tree_branch_length_scale`. The Q-based table includes foreground length
multipliers at the sites selected by `--percent_foreground_sites`.

## Related pages

- [Simulating molecular convergence](https://github.com/kfuku52/csubst/wiki/Simulating-molecular-convergence)
- [csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search)
- [csubst benchmark](https://github.com/kfuku52/csubst/wiki/csubst-benchmark)
