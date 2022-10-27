Using the `--foreground` option, you can specify focal lineages, whose branch combinations are identified in the CSUBST output files. The input file should be a tsv containing 2 columns without a header:
```
1	Homo_sapiens_.*
2	Mus_musculus_.*
3	Danio_rerio_.*
```
The first column specifies the unique identifier of lineages.

The second column is the [regex](https://docs.python.org/3/howto/regex.html)-compatible leaf label specification. For example, `Homo_sapiens_.*` allows **csubst** to select all leaves with the prefix `Homo_sapiens_` and their ancestors as foreground branches.

![foreground](https://user-images.githubusercontent.com/19270515/86127416-1e2e1a80-bae0-11ea-9a1f-31c19c81e948.png)