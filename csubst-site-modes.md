## Supported modes

- `intersection` (default)
- `lineage`
- `set,SUBTYPE,EXPR`

## Preparation (PGK example)

```bash
# Prepare bundled test data and run analyze once
csubst dataset --name PGK
csubst analyze \
  --alignment_file alignment.fa \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt
```

## Output directory names (examples)

| Mode | Example output directory |
|---|---|
| `intersection` | `csubst_site.branch_id23,51` |
| `lineage` | `csubst_site.lineage.branch_id63,2` |
| `set,SUBTYPE,EXPR` | `csubst_site.set.any2spe.expr44_or_9_or_61` |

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
  --alignment_file alignment.fa \
  --rooted_tree_file tree.nwk \
  --branch_id 23,51
```

Tree figure (`csubst_site.tree_site.pdf`):

![](https://github.com/user-attachments/assets/ba2deae9-c3b8-4e5b-b223-1674430bb21c)

### lineage

```bash
csubst site \
  --alignment_file alignment.fa \
  --rooted_tree_file tree.nwk \
  --mode lineage \
  --branch_id 63,2
```

![](https://github.com/user-attachments/assets/b49a433e-901e-4db0-804d-b2c00bd08f5c)

### set

```bash
csubst site \
  --alignment_file alignment.fa \
  --rooted_tree_file tree.nwk \
  --mode 'set,any,23-51'

```

![image](https://github.com/user-attachments/assets/4a5fa828-6575-4b6c-ba84-678a112dfec9)


## Representative table columns in `csubst_site.tsv`

| Mode | Example mode-specific columns |
|---|---|
| `intersection` | `S_sub_23`, `S_sub_51`, `N_sub_23`, `N_sub_51` |
| `lineage` | `S_sub_63`, `S_sub_60`, ..., `S_sub_12` and matching `N_sub_*` |
| `set,SUBTYPE,EXPR` | `N_set_expr`, `N_set_expr_prob` |

For detailed interpretation of each table/plot, see:
[Interpreting output files of `csubst site`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site)
