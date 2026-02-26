## Supported modes

- `intersection` (default)
- `lineage`
- `set,SUBTYPE,EXPR`

## Preparation (PGK example)

```bash
# Prepare bundled test data and run analyze once
csubst dataset --name PGK
csubst analyze \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt
```

## Output directory names (examples)

| Mode | Example output directory |
|---|---|
| `intersection` | `csubst_site.branch_id23,51` |
| `lineage` | `csubst_site.lineage.branch_id63,2` |
| `set,SUBTYPE,EXPR` | `csubst_site.set.any.expr44_or_9_or_61` |

## Output file matrix (default settings)

| Output file | intersection | lineage | set |
|---|---|---|---|
| `csubst_site.outputs.tsv` | yes | yes | yes |
| `csubst_site.pdf` | yes | yes | yes |
| `csubst_site.tsv` | yes | yes | yes |
| `csubst_site.tree_site.pdf` | yes | yes | yes |
| `csubst_site.tree_site.tsv` | yes | yes | yes |
| `csubst_site.state.pdf` | yes | no | no |
| `csubst_site.state_N.tsv` | yes | no | no |
| `csubst_site.state_S.tsv` | yes | no | no |
| `csubst_site.tree.pdf` | no | yes | no |

The matrix above reflects real outputs generated with the commands shown below.

## Mode examples (command + tree/site figure pair)

### intersection (default)

```bash
csubst site \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51
```

Tree figure (`csubst_site.tree_site.pdf`):

![](https://github.com/user-attachments/assets/ba2deae9-c3b8-4e5b-b223-1674430bb21c)

### lineage

```bash
csubst site \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --mode lineage \
  --branch_id 63,2
```

![](https://github.com/user-attachments/assets/b49a433e-901e-4db0-804d-b2c00bd08f5c)

### set

```bash
csubst site \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --mode 'set,any,23-51'
```

![image](https://github.com/user-attachments/assets/4a5fa828-6575-4b6c-ba84-678a112dfec9)

### Set-mode posterior probability (PP)

In `csubst site --mode "set,<type>,<expr>"`, site probabilities are computed from **branch-wise nonsynonymous substitution PP** and then combined by the set expression.

- `<type>=any`: one PP value per site per branch (`sum` over all amino-acid transitions)
- `<type>=spe`: one PP value per site per descendant amino acid (`sum` over source states)

For each branch/channel, a boolean mask is created by:

- `PP >= --min_single_prob`

The expression is then evaluated with both boolean and PP propagation:

- `|` : bool OR, PP = `max`
- `&` : bool AND, PP = `min`
- `-` : bool `left AND NOT right`, PP = left PP
- `^` : bool XOR, PP = `max`

`A` means “all other non-root branches”; its PP is the per-site/channel maximum across those branches.

Final site-level outputs:

- `N_set_expr` (selected or not)
- `N_set_expr_prob` (site PP; max across channels)
- for `spe`, channel info (`N_set_expr_channel_index/label`) is also stored.

Displayed sites in `csubst_site.tree_site.*` are selected from `N_set_expr` and ranked by `N_set_expr_prob` when too many sites are available.


## Representative table columns in `csubst_site.tsv`

| Mode | Example mode-specific columns |
|---|---|
| `intersection` | `S_sub_23`, `S_sub_51`, `N_sub_23`, `N_sub_51` |
| `lineage` | `S_sub_63`, `S_sub_60`, ..., `S_sub_12` and matching `N_sub_*` |
| `set,SUBTYPE,EXPR` | `N_set_expr`, `N_set_expr_prob` |

For detailed interpretation of each table/plot, see:
[Interpreting output files of `csubst site`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site)
