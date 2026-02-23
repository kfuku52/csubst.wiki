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

![Intersection mode tree+site plot (PGK)](csubst-site-mode-intersection-tree-site-pgk.png)

Site figure (`csubst_site.pdf`):

![Intersection mode site summary PDF (PGK)](csubst-site-mode-intersection-site-summary-pgk.png)

### lineage

```bash
csubst site \
  --alignment_file alignment.fa \
  --rooted_tree_file tree.nwk \
  --mode lineage \
  --branch_id 63,2
```

Tree figure (`csubst_site.tree_site.pdf`):

![Lineage mode tree+site plot (PGK)](csubst-site-mode-lineage-tree-site-pgk.png)

Site figure (`csubst_site.pdf`):

<img width="1932" height="1571" alt="image" src="https://github.com/user-attachments/assets/f40e5b29-377f-4270-8f7a-fa67b316ea34" />

### set

```bash
csubst site \
  --alignment_file alignment.fa \
  --rooted_tree_file tree.nwk \
  --mode 'set,any,23-51'
```

Tree figure (`csubst_site.tree_site.pdf`):

![Set mode tree+site plot (PGK)](csubst-site-mode-set-tree-site-pgk.png)

For `--mode set`, the tree title now includes both the expression and substitution type:
`Focal branch IDs: ...; Operation: 23-51 (any2any)`

Site figure (`csubst_site.pdf`):

![Set mode site summary PDF (PGK)](csubst-site-mode-set-site-summary-pgk.png)

Examples of the three non-OR operators in `any2any`:

```bash
csubst site --alignment_file alignment.fa --rooted_tree_file tree.nwk --mode 'set,any2any,23&51'
csubst site --alignment_file alignment.fa --rooted_tree_file tree.nwk --mode 'set,any2any,23-51'
csubst site --alignment_file alignment.fa --rooted_tree_file tree.nwk --mode 'set,any2any,23^51'
```

![Set mode operators in any2any (PGK)](csubst-site-mode-set-operators-any2any-pgk.png)

Examples with other substitution types (`any2spe`, `spe2any`, `spe2spe`) using the same expression:

```bash
csubst site --alignment_file alignment.fa --rooted_tree_file tree.nwk --mode 'set,any2any,23-51'
csubst site --alignment_file alignment.fa --rooted_tree_file tree.nwk --mode 'set,any2spe,23-51'
csubst site --alignment_file alignment.fa --rooted_tree_file tree.nwk --mode 'set,spe2any,23-51'
csubst site --alignment_file alignment.fa --rooted_tree_file tree.nwk --mode 'set,spe2spe,23-51'
```

![Set mode substitution-type comparison (PGK)](csubst-site-mode-set-stat-types-pgk.png)

## Representative table columns in `csubst_site.tsv`

| Mode | Example mode-specific columns |
|---|---|
| `intersection` | `S_sub_23`, `S_sub_51`, `N_sub_23`, `N_sub_51` |
| `lineage` | `S_sub_63`, `S_sub_60`, ..., `S_sub_12` and matching `N_sub_*` |
| `set,SUBTYPE,EXPR` | `N_set_expr`, `N_set_expr_prob` |

For detailed interpretation of each table/plot, see:
[Interpreting output files of `csubst site`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site)
