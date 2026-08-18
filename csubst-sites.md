# csubst sites

`csubst sites` summarizes site-wise substitution and convergence patterns for
selected branches or branch sets. It is usually run after `csubst search`, once
you have chosen branch IDs or branch combinations to inspect.

`csubst site` remains available as a legacy alias, but the wiki uses
`csubst sites`.

## Minimal command

```bash
csubst sites \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51
```

## When to use it

Use `csubst sites` when you want to:

- inspect which sites drive a convergence signal
- compare substitutions in selected branch pairs or branch sets
- visualize branch IDs and high-scoring sites on a tree
- run lineage-mode or set-mode site summaries
- map convergent substitutions onto protein structures with `--pdb`
- score selected amino-acid substitutions with VESM-35M

## Main modes

- `intersection`: summarize combinatorial substitutions in selected branches
- `lineage`: summarize substitutions along an ancestor-to-descendant path
- `set,SUBTYPE,EXPR`: use set algebra over branch-wise substitution support

The default mode is `intersection`.

## Optional VESM-35M scoring

VESM-35M scores atomic amino-acid substitutions in selected branches:

```bash
pip install 'csubst[vep]'
csubst download --resource vesm-35m

csubst sites \
  --alignment_file untrimmed_cds.fa.gz \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51 \
  --vep_model vesm-35m
```

Use an aligned full-length CDS FASTA; removing columns removes the sequence
context required by VESM. VESM currently supports `intersection` and `lineage`
modes with `--nonsyn_recode no`. `--vep_min_event_pp` controls which atomic
events are scored, and `--vep_plot yes` writes the VESM tree + branch-by-site
plot.

For common options, run `csubst sites -h`. To include advanced options, run:

```bash
csubst sites --help-advanced
```

## Output files

`csubst sites` writes branch-set-specific job directories such as:

- `csubst_sites.branch_id23,51`
- `csubst_sites.lineage.branch_id63,2`
- `csubst_sites.set.any.expr23_minus_51`

Common files inside a site-job directory include:

- `csubst_sites.tsv`
- `csubst_sites.pdf`
- `csubst_sites.tree_site.pdf`
- `csubst_sites.tree_site.tsv`
- `csubst_sites.outputs.tsv`
- optional `csubst_sites.vesm.tsv` and `csubst_sites.vesm_tree_site.*`

For output interpretation, see:
[Interpreting output files of `csubst sites`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site)

## Related pages

- [`csubst sites` modes](https://github.com/kfuku52/csubst/wiki/csubst-site-modes)
- [csubst download](https://github.com/kfuku52/csubst/wiki/csubst-download)
- [Mapping convergent substitutions on protein structures](https://github.com/kfuku52/csubst/wiki/Mapping-convergent-substitutions-on-protein-structures)
- [Inspecting spurious convergence using `csubst sites`](https://github.com/kfuku52/csubst/wiki/Inspecting-spurious-convergence-using-csubst-site)
- [csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search)
- [csubst inspect](https://github.com/kfuku52/csubst/wiki/csubst-inspect)
