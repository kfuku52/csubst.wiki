## Specifying foreground lineages

Using the `--foreground` option with `--fg_format 1` (default setting), you can specify focal lineages, whose branch combinations are identified in the CSUBST output files. You can also start the pairwise and higher-order search from foreground-targeted branch combinations with `--exhaustive_until 1` (see [here](https://github.com/kfuku52/csubst/wiki/Analysis-of-higher-order-convergence)). The input file of `--foreground` should be a tsv containing 2 columns without a header:
```
1	Homo_sapiens_.*
2	Mus_musculus_.*
3	Danio_rerio_.*
```
The first column specifies the unique identifier of lineages.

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

Other options can be combined to accurately specify complex foreground combinations as below.

![foreground](https://user-images.githubusercontent.com/19270515/86127416-1e2e1a80-bae0-11ea-9a1f-31c19c81e948.png)

## Specifying foreground lineages for multiple traits

To analyze multiple traits in a single CSUBST run, use `--fg_format 2`. This format allows `--foreground` to accept a TSV file with a header line indicating foreground lineages for multiple traits. In this context, lineage ID `0` denotes a background lineage. Example files for `--fg_format 1` (named `foreground.txt`) and `--fg_format 2` (named `foreground.tsv`) can be found with `csubst dataset --name PEPC`.

The table below shows an example of specifying lineages for different traits:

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
