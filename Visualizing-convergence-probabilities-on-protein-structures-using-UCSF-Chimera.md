## On Terminal
```
csubst dataset --name PGK

iqtree \
-s alignment.fa \
-te tree.nwk \
-m ECMK07+F+R4 \
--seqtype CODON1 \
--threads-max 4 \
--ancestral \
--rate \
--redo

# Run csubst analyze
csubst analyze \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--codon_table 1 \
--omega_method rec \
--foreground foreground.txt \
--fg_stem_only yes \
--force_exhaustive yes \
--max_arity 2 \
--nslots 4


csubst site \
--nslots 4 \
--codon_table 1 \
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