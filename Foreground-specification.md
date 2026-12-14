## Specifying foreground lineages

The **foreground** consists of the branches you want to compare.
For example, if a trait evolved independently in two groups of species,
you might choose the branches leading to those groups. Supply the names
of the sampled sequences in each group. CSUBST uses their positions
in the rooted gene tree to identify the branches.

By default, `csubst search` labels foreground combinations in its
output. To start the search with foreground combinations only, see
[the higher-order search guide](https://github.com/kfuku52/csubst/wiki/Analysis-of-higher-order-convergence)
for `--exhaustive_until 1`.

## One trait

Use `--foreground foreground.txt` with the default `--fg_format 1`.
The file has two tab-separated columns and no header. These three
rows specify three lineages by matching sequence names.

```
1	Homo_sapiens_.*
2	Mus_musculus_.*
3	Danio_rerio_.*
```
The first column assigns a lineage ID. Repeat an ID to group multiple sequences.

The second column is a [regex](https://docs.python.org/3/howto/regex.html)-compatible
leaf-label specification. For example, `Homo_sapiens_.*` matches leaves with
the prefix `Homo_sapiens_`.

For `search` and `inspect`, `--fg_stem_only yes` is the default:
CSUBST selects the stem of each fully foreground clade. With
`--fg_stem_only no`, branches within those foreground clades are also included.
An ancestor with background descendants is not automatically marked foreground
just because one matching leaf is below it. Use `csubst inspect` and its branch
maps to verify the selection.

`sites` instead accepts `--branch_id`; use `--branch_id fg` with
`--cb_file csubst_search/csubst_cb_2.tsv` to read foreground combinations from
the default search output. It does not accept `--foreground` or `--fg_stem_only`.
`scan` has its own `--scan_unit_mode` controls;
see [csubst scan](https://github.com/kfuku52/csubst/wiki/csubst-scan).

In `scan`, repeated nonzero IDs also group the `support_lineage_*` output
columns. Paralogs or species assigned to the same phenotypic origin can share
one ID, even when they form disconnected gene-tree clades. Distinct origins
must use distinct IDs for that interpretation; assigning ID `1` everywhere
makes grouped support at most one. This uses the same foreground file.

`--fg_exclude_wg yes` excludes within-lineage combinations from the foreground
set. If disconnected foreground clades share one lineage ID and you want to
compare them, use `--fg_exclude_wg no` or assign distinct lineage IDs.

The diagram shows how the branch selection changes when you combine these options.

![foreground](https://user-images.githubusercontent.com/19270515/86127416-1e2e1a80-bae0-11ea-9a1f-31c19c81e948.png)

## Specifying foreground lineages for multiple traits

Use `--fg_format 2` for a table with one column per trait. A zero
marks background sequences for that trait. The [plant phosphoenolpyruvate
carboxylase (PEPC) dataset](https://github.com/kfuku52/csubst/wiki/csubst-dataset) includes both
`foreground.txt` (format 1) and `foreground.tsv` (format 2). In the
table below a sequence can belong to several foregrounds.

Trait names remain unchanged in tables and plot labels. Unsafe filename
characters are percent-encoded in per-trait output filenames: `C4/CAM` becomes
`C4%2FCAM`, while the literal name `C4%2FCAM` becomes `C4%252FCAM`. Simple
existing filenames remain unchanged. Standard URL percent decoding recovers
the original trait name.

name | C4 | C4_monocot | C4_dicot | crop
-- | -- | -- | -- | --
Alternanthera_ficoidea_.* | 0 | 0 | 0 | 0
Alternanthera_pungens_.* | 1 | 0 | 1 | 0
Alternanthera_sessilis_.* | 0 | 0 | 0 | 0
Amaranthus_hypochondriacus_.* | 1 | 0 | 1 | 1
Amborella_trichopoda_.* | 0 | 0 | 0 | 0
