Using the `--foreground` option, you can run a focused analysis for branches of interest. The input file should be a tsv containing 2 columns without a header, and looks like this:
```
1	Homo_sapiens_.*
2	Mus_musculus_.*
3	Danio_rerio_.*
```
The first column specifies the unique identifier of lineages.

The second column is a regex-supported leaf label. For example, `Homo_sapiens_.*` allows **csubst** to select all leaves with the prefix `Homo_sapiens_` and their ancestors as foreground branches.

More details will come soon!