# csubst sites

Once you have identified a branch pair with [`csubst search`](https://github.com/kfuku52/csubst/wiki/csubst-search),
use `csubst sites` to see which alignment positions contributed to its
convergence estimate. The output shows the inferred substitutions at
each site and their support on the selected branches.

## Minimal command

This example uses the [phosphoglycerate kinase (PGK) dataset](https://github.com/kfuku52/csubst/wiki/csubst-dataset).
The supplied foreground pair comprises the branch leading to one
opossum gene copy (23) and the branch entering a clade of eight
placental mammal sequences (51). Use the IDs from your own
`csubst_b.tsv` when working with a different tree.

```bash
csubst sites \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51
```

The command uses [joint endpoint probabilities](https://github.com/kfuku52/csubst/wiki/Joint-endpoint-posteriors)
by default since version 1.16.0. Its legacy alias is `csubst site`.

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

For `--pdb besthit`, use `--database_search local` with an existing BLAST+
or MMseqs2 protein database to keep the query sequence local.
See [local sequence searches](https://github.com/kfuku52/csubst/wiki/Mapping-convergent-substitutions-on-protein-structures#local-sequence-searches).

<a id="optional-vesm-35m-scoring"></a>

## VESM-35M variant-effect scoring

Install the optional scoring dependencies and prefetch the model:

```bash
python -m pip install "csubst[vep] @ git+https://github.com/kfuku52/csubst"
csubst download --resource vesm-35m
```

`csubst sites` can score posterior-supported amino-acid substitutions on the
selected branches with VESM-35M. Use the **full-length, codon-aligned CDS** as
`--alignment_file`; do not pass an alignment from which columns were removed by
trimAl or a similar program. CSUBST reconstructs the full-length ancestral
protein context before applying its own internal site filters.
When `--pdb` is also requested, `besthit` searching and PDB-to-alignment MAFFT
mapping use the tip AA alignment translated directly from this original codon
alignment. Internal removal of tip-invariant sites therefore does not shorten
the structure-search query or change its alignment coordinates.

For this example, switch to the plant phosphoenolpyruvate carboxylase
(PEPC) dataset in a separate empty directory. Its `alignment.fa.gz` is
trimmed. Use `untrimmed_cds.fa.gz` for the full-length alignment
required by VESM.

```bash
csubst dataset --name PEPC

# Replace ANC,DES with numerical branch IDs reported by csubst inspect/search.
csubst sites \
  --alignment_file untrimmed_cds.fa.gz \
  --rooted_tree_file tree.nwk \
  --mode lineage \
  --branch_id ANC,DES \
  --vep_model vesm-35m \
  --vep_min_event_pp 0.8 \
  --tree_site_plot_format png
```

`--mode intersection` is also supported, including multiple branch IDs and
`--branch_id fg`. VESM support for `--mode set` and nonsynonymous recoding is
intentionally disabled in the initial implementation. The event threshold is
inclusive: an atomic parent-AA/child-AA event is scored when its `event_pp`
is at least `--vep_min_event_pp`. This is a joint endpoint probability by
default, or a product of node marginals with `--substitution_posterior marginal`.

The run writes a long `*.vesm.tsv` event table, VESM columns in the ordinary
wide sites table, and `*.vesm_tree_site.tsv` plus a tree/branch-by-site figure.
In the figure, marker size is substitution posterior probability and color is
the raw VESM log-likelihood ratio (LLR; lower values indicate a more deleterious
substitution). With `--pdb`, mapped residues are colored on the same continuous
red-white-blue scale in the PyMOL session. When multiple events
map to one residue, `--vep_site_aggregate` controls the structure score.

A GPU is not required. `--vep_device auto` prefers CUDA, then Apple MPS, and
falls back to CPU. The first scoring run downloads the pinned model unless it
was prefetched with `csubst download --resource vesm-35m`; subsequent runs reuse
both the model and the interprocess-locked mutation-score cache.

Cache locations and offline preparation are described in
[csubst download](https://github.com/kfuku52/csubst/wiki/csubst-download).

For common options, run `csubst sites -h`. To include advanced options, run:

```bash
csubst sites --help-advanced
```

## Output files

The CLI defaults are `--outdir csubst_sites --output_prefix csubst`.
It writes branch-set-specific job directories under `--outdir`, for example:

- `csubst_sites/csubst.branch_id23,51`
- `csubst_sites/csubst.lineage.branch_id63,2`
- `csubst_sites/csubst.set.any.expr23_minus_51`

Common files inside a site-job directory include:

- `csubst.tsv`
- `csubst.pdf`
- `csubst.tree_site.pdf`
- `csubst.tree_site.tsv`
- `csubst.outputs.tsv`
- optional `csubst.vesm.tsv` and `csubst.vesm_tree_site.*`

Changing `--output_prefix` changes both the job-directory stem and these file
stems. The run log stays at `csubst_sites/csubst.log` with the default settings;
use the per-job `csubst.outputs.tsv` manifest to locate generated artifacts.

For output interpretation, see:
[Interpreting output files of `csubst sites`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site)

## Related pages

- [`csubst sites` modes](https://github.com/kfuku52/csubst/wiki/csubst-site-modes)
- [csubst download](https://github.com/kfuku52/csubst/wiki/csubst-download)
- [Mapping convergent substitutions on protein structures](https://github.com/kfuku52/csubst/wiki/Mapping-convergent-substitutions-on-protein-structures)
- [Inspecting spurious convergence using `csubst sites`](https://github.com/kfuku52/csubst/wiki/Inspecting-spurious-convergence-using-csubst-site)
- [csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search)
- [csubst inspect](https://github.com/kfuku52/csubst/wiki/csubst-inspect)
