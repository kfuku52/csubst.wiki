# Typical workflow

This PGK example uses an empty working directory and the default output layout.
Install CSUBST first using the [installation guide](https://github.com/kfuku52/csubst/wiki/Installation-and-test-run).

```bash
# 1) Prepare a toy dataset
csubst dataset --name PGK

# 2) Validate inputs and inferred IQ-TREE paths
csubst doctor \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt

# 3) Run convergence analysis
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --iqtree_model ECMK07+F+R4

# 4) Scan foreground recurrent substitutions directly
csubst scan \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --scan_unit_mode clade \
  --scan_other_scope all \
  --scan_rate_event_mode posterior_sum \
  --scan_rate_exposure endpoint \
  --scan_pvalue_calibration full_scan \
  --scan_n_permutations 1000 \
  --threads 8

# 5) Inspect site-wise convergence for a branch pair
csubst sites \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51 \
  --outdir csubst_sites \
  --output_prefix csubst
```

All analysis subcommands accept `--outdir`, `--output_prefix`, and `--log_file`.
The `sites` command creates one branch-selection directory under `--outdir` for
each requested branch set.

The scan settings above use the default joint observation model and its required
`endpoint` exposure. The 1,000 permutations are for the documented analysis;
a small permutation count can check execution but is not sufficient for inference.
For IQ-TREE reuse, doctor checks, and reruns, see
[input and output behavior](https://github.com/kfuku52/csubst/blob/master/docs/CLI_SAFETY.md).

The scan settings above request a calibrated foreground-vs-control analysis;
see [csubst scan](https://github.com/kfuku52/csubst/wiki/csubst-scan) for its
statistical assumptions and historical examples. For model-assisted scoring,
see [VESM-35M variant-effect scoring](https://github.com/kfuku52/csubst/wiki/csubst-sites#vesm-35m-variant-effect-scoring).
