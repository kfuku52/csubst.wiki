# csubst site updates (v1.7.5)

This page summarizes recent updates to `csubst site --mode`, especially `lineage` and `set`.

## Supported modes

`csubst site --mode` now supports:
- `intersection` (default)
- `lineage`
- `set,EXPR`

Legacy modes (`each`, `all`, `clade`, `total`) are removed from `site` mode.

## Lineage mode

### Branch specification
- Use: `--mode lineage --branch_id ANC,DES`
- `ANC` must be an ancestor of `DES`.

### Output directory naming
- `csubst_site.lineage.branch_idANC,DES`

### Output files
- `csubst_site.<id>.fa`
- `csubst_site.<id>.pdf`
- `csubst_site.<id>.pymol.pse`
- `csubst_site.<id>.tsv`
- `csubst_site.<id>.tree.pdf` (lineage only)

### PDF rows
For a lineage path with `N` branches, the PDF includes `N+2` rows:
1. Branch-wise substitutions in the entire tree
2. Branch-wise substitutions in the targets
3..(N+2). Branch-wise substitutions in each lineage branch

Additional behavior:
- Branch-specific rows use y-axis range `0–1.0`.
- A branch-distance colorbar is shown at the bottom.
- Colorbar ticks are in actual branch-length units.

## Set mode

### Expression syntax
Use `set,EXPR` with operators:
- `|` union
- `-` difference
- `&` intersection
- `^` symmetric difference
- parentheses `(` `)`

Examples:
- `set,117|48`
- `set,((117|48)-A)`

### `A` token (all other branches)
`A` means "all other non-root branches" in the tree, excluding explicitly named branches in the expression.

Example interpretation:
- `((117|48)-A)`:
  substitutions in branch 117 or 48, but not in any other branch.

### Output directory naming
Set expressions are encoded into safe output folder names, e.g.:
- `set,117|48` -> `csubst_site.set.expr117_or_48`
- `set,((117|48)-A)` -> `csubst_site.set.exprlp_lp_117_or_48_rp_minus_all_other_rp`

### Output files
Set mode now mirrors lineage core outputs (without tree plot):
- `csubst_site.<id>.fa`
- `csubst_site.<id>.pdf`
- `csubst_site.<id>.pymol.pse`
- `csubst_site.<id>.tsv`

Not produced in set mode:
- `csubst_site.<id>.tree.pdf`
- `csubst_site.state.pdf`
- `csubst_site.state_N.tsv`
- `csubst_site.state_S.tsv`
- `csubst_site.<id>.pymol.pdf`

### PDF rows in set mode
For expression `set,((117|48)-A)`, rows are:
1. Branch-wise substitutions in the entire tree
2. Branch-wise substitutions in the targets
3. Substitutions in branch_id 117
4. Substitutions in branch_id 48
5. Substitutions in A
6. Substitutions in ((117|48)-A)

Notes:
- Branch rows use y-axis `0–1.0`.
- `A` row uses y-axis `0–1.0` and shows boolean OR across all branches represented by `A`.

### TSV columns for set mode with `A`
When `A` is used, TSV includes:
- `N_set_other`
- `N_set_other_prob`
- `S_set_other_prob`
- `N_set_A`
- `N_set_A_prob`
- `S_set_A_prob`
- `N_set_expr`
- `N_set_expr_prob`

`N_set_A*` and `S_set_A_prob` are explicit aliases for the `*_set_other*` values.
