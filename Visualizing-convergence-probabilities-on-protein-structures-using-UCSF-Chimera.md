## On Terminal
```
# Obtain an example dataset
csubst dataset --name PGK

# Run csubst analyze
csubst analyze \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--iqtree_model ECMK07+F+R4 \
--omega_method submodel \
--foreground foreground.txt \
--fg_stem_only yes \
--force_exhaustive yes \
--max_arity 2 \
--threads 4

# Run csubst site
csubst site \
--threads 4 \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--branch_id 23,51 \
--ml_anc no \
--untrimmed_cds untrimmed_cds.fa
```

## On UCSF Chimera
```
# Presets -> Interactive 3 (hydrophobicity surface)
# Favorites -> Command Line
set bg_color white
color grey
set silhouette
# Tools -> Structure Analysis -> Define Attribute -> File name: csubst_site_Homo_sapiens_ENSG00000170950.chimera.txt -> Open

```