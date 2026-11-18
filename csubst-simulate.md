# csubst simulate

`csubst simulate` generates a codon alignment under a user-defined convergent
evolution scenario on the input tree. It can also export a true ancestral-state
reconstruction bundle that can be supplied to `csubst search` for validation.

## Minimal command

```bash
csubst simulate \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --num_simulated_site 500 \
  --percent_convergent_site 20 \
  --convergent_amino_acids random1
```

## When to use it

Use `csubst simulate` when you want to:

- generate positive-control alignments with known convergent pressure
- compare estimated ancestral states against true simulated states
- test how search settings behave under controlled branch and site scenarios
- build benchmark datasets for method validation

## Common options

- `--num_simulated_site`
- `--percent_convergent_site`
- `--convergent_amino_acids`
- `--background_omega`
- `--foreground_omega`
- `--foreground_scaling_factor`
- `--simulate_asrv no|file|mixture`
- `--simulate_eq_freq auto|iqtree|alignment`
- `--export_true_asr yes|no`
- `--export_expected_omega yes|no`
- `--simulate_seed`

For common options, run `csubst simulate -h`. To include advanced options, run:

```bash
csubst simulate --help-advanced
```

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

With `--export_expected_omega yes`, `simulate` also writes
`csubst_expected_omega.tsv`. The table gives expected N and S convergence counts
under the actual simulation and under background Q on the focal branches,
plus their `omegaCany2spe_expected` ratio. With true-ASR export enabled, it also
contains the realized N and S counts and their ratio using the same background
denominators. See [the method and output columns](https://github.com/kfuku52/csubst/blob/master/docs/SIMULATE_EXPECTED_OMEGA.md).

With `--simulate_asrv file`, IQ-TREE's posterior mean `Rate` is preferred
when the file also contains `C_Rate`. A zero site rate preserves the root
codon at every node. The true-ASR tree records baseline lengths after
`--tree_scaling_factor`. Foreground length multipliers apply at convergent
sites and are included in the Q-based table.

## Related pages

- [Simulating molecular convergence](https://github.com/kfuku52/csubst/wiki/Simulating-molecular-convergence)
- [csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search)
- [csubst benchmark](https://github.com/kfuku52/csubst/wiki/csubst-benchmark)
