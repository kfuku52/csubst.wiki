# `csubst sites` modes

This page keeps the historical file name, but the current command is
`csubst sites` (`csubst site` remains a legacy alias).

For a command overview, see:
[csubst sites](https://github.com/kfuku52/csubst/wiki/csubst-sites)

## Supported modes

- `intersection` (default)
- `lineage`
- `set,SUBTYPE,EXPR`

## Preparation (PGK example)

```bash
# Prepare bundled test data and run search once
csubst dataset --name PGK
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --iqtree_model ECMK07+F+R4
```

## Output directory names (examples)

These examples use `--outdir csubst_sites --output_prefix csubst`. File names
in the matrix below are relative to each job directory. A custom prefix also
changes the directory stem.

| Mode | Example output directory |
|---|---|
| `intersection` | `csubst_sites/csubst.branch_id23,51` |
| `lineage` | `csubst_sites/csubst.lineage.branch_id63,2` |
| `set,SUBTYPE,EXPR` | `csubst_sites/csubst.set.any.expr44_or_9_or_61` |

If you pass a single branch ID to `intersection` mode, CSUBST still uses an
`intersection`-style output directory, but the run switches to single-branch
substitution mapping.

## Output file matrix (default settings)

| Output file | intersection | lineage | set |
|---|---|---|---|
| `csubst.outputs.tsv` | yes | yes | yes |
| `csubst.pdf` | yes | yes | yes |
| `csubst.tsv` | yes | yes | yes |
| `csubst.tree_site.pdf` | yes | yes | yes |
| `csubst.tree_site.tsv` | yes | yes | yes |
| `csubst.state.pdf` | yes | no | no |
| `csubst.state_N.tsv` | yes | no | no |
| `csubst.state_S.tsv` | yes | no | no |
| `csubst.tree.pdf` | no | yes | no |

The matrix above assumes:

- `--tree_site_plot yes`
- `--site_state_plot yes`
- no extra `--pdb` outputs
- `--vep_model none` (the default)

Single-branch `intersection` runs also write the state-summary files when
`--site_state_plot yes`.

## VESM-35M mode compatibility

`--vep_model vesm-35m` is supported in `intersection` and `lineage` modes. It is
not supported in `set` mode or together with nonsynonymous-state recoding; use
`--nonsyn_recode no` and a full-length codon alignment.

VESM adds the following outputs, with a structure ID inserted in the name when
`--pdb` is also used:

- `csubst.vesm.tsv`
- `csubst.vesm_tree_site.tsv`
- `csubst.vesm_tree_site.pdf/png/svg`

## Mode examples

### `intersection`

```bash
csubst sites \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51
```

Tree figure (`csubst.tree_site.pdf`):

![](https://github.com/user-attachments/assets/ba2deae9-c3b8-4e5b-b223-1674430bb21c)

### `lineage`

```bash
csubst sites \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --mode lineage \
  --branch_id 63,2
```

![](https://github.com/user-attachments/assets/b49a433e-901e-4db0-804d-b2c00bd08f5c)

### `set`

```bash
csubst sites \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --mode 'set,any,23-51'
```

![image](https://github.com/user-attachments/assets/4a5fa828-6575-4b6c-ba84-678a112dfec9)

## Set-mode posterior probability logic

In `csubst sites --mode "set,<type>,<expr>"`, site probabilities are computed
from branch-wise nonsynonymous substitution support and then combined by the set
expression.

- `<type>=any`: one PP value per site per branch (`sum` over all amino-acid transitions)
- `<type>=spe`: one PP value per site per descendant amino acid (`sum` over source states)

Per branch/channel, boolean support is created with:

- `PP >= --min_single_prob`

The expression is then evaluated with both boolean and PP propagation:

- `|`: bool OR, PP = `max`
- `&`: bool AND, PP = `min`
- `-`: bool `left AND NOT right`, PP = left PP
- `^`: bool XOR, PP = `max`

`A` means “all other non-root branches”; its PP is the per-site/channel maximum
across those branches.

Final site-level outputs:

- `N_set_expr`
- `N_set_expr_prob`
- for `spe`, also `N_set_expr_channel_index` and `N_set_expr_channel_label`

Displayed sites in `csubst.tree_site.*` are selected from `N_set_expr` and
ranked by `N_set_expr_prob` when more candidate sites are available than
`--tree_site_plot_max_sites`.

## Representative columns in `csubst.tsv`

| Mode | Example mode-specific columns |
|---|---|
| `intersection` | `S_sub_23`, `S_sub_51`, `N_sub_23`, `N_sub_51`, `OCNany2spe` |
| `lineage` | `S_sub_63`, `S_sub_60`, ... and matching `N_sub_*` |
| `set,SUBTYPE,EXPR` | `N_set_expr`, `N_set_expr_prob`, `N_set_expr_channel_label` |

For detailed file-by-file interpretation, see:
[Interpreting output files of `csubst sites`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site)
