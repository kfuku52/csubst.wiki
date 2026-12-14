# Typical workflow

This walkthrough follows two branches of a gene tree from a codon
alignment to the individual sites where both branches independently
acquired the same amino acid.

The [phosphoglycerate kinase (PGK) dataset](https://github.com/kfuku52/csubst/wiki/csubst-dataset)
contains 33 vertebrate gene sequences aligned over 417 codons. Its
`foreground.txt` file names the lineages of interest. On the supplied
rooted tree, branch 23 leads to one opossum gene copy. Branch 51 leads
to the common ancestor of eight placental mammal sequences.

[Install CSUBST](https://github.com/kfuku52/csubst/wiki/Installation-and-test-run) and start in an empty
directory. The first command copies the data. The second checks that
the files agree. The search then uses the supplied IQ-TREE fit
(`ECMK07+F+R4`) to estimate convergence for pairs of branches.

```bash
# 1) Copy the PGK example files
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

## Read the results

1. In `csubst_search/csubst_b.tsv`, look for the two branches marked
   `is_fg = Y`. Find their IDs in the same row of `csubst_search/csubst_cb_2.tsv`.
   The [search output guide](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-analyze)
   explains how to compare `OCNany2spe`, the estimated count of convergent
   amino acid changes, with the convergence ratio `omegaCany2spe`.
2. Open `csubst_sites/csubst.branch_id23,51/csubst.pdf` to see where
   those changes occur. On your own data, substitute the branch IDs from
   your tree. See [site output files](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site).
3. The [scan](https://github.com/kfuku52/csubst/wiki/csubst-scan) in step 4 is a separate analysis. It
   looks for recurrent changes across the specified foreground clades
   and compares them with changes on other branches. The example uses
   1,000 permutations to evaluate enrichment and writes to `csubst_scan/`.

## Comparing with other examples

For branches 23 and 51, the workflow above gave `OCNany2spe = 5.2313`
and `omegaCany2spe = 1.9107` with CSUBST 1.19.12. The search reused
the bundled IQ-TREE results. In the [codon model comparison](https://github.com/kfuku52/csubst/wiki/Choosing-a-codon-model),
refitting the same model (`ECMK07+F+R4`) gave 1.9257. Fitting the
current default (`ECMK07_GY0K+F+R4`) gave 12.3370. To reproduce a
published estimate, check both the model name and which fit was used.

All analysis commands accept `--outdir`, `--output_prefix` and `--log_file`.
See [input and output behavior](https://github.com/kfuku52/csubst/blob/master/docs/CLI_SAFETY.md) for fit reuse and
reruns, and [VESM-35M variant-effect scoring](https://github.com/kfuku52/csubst/wiki/csubst-sites#vesm-35m-variant-effect-scoring)
for optional scoring of the substitutions.
