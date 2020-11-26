**csubst** can simulate codon evolution along the rooted tree in `tree.nwk` with convergence in the taxa listed in `foreground.txt`. Parameters such as codon frequencies are estimated from `alignment.fa`. Please make sure to install **pyvolve** to use this function.
```
# Run csubst simulate
csubst simulate \
--codon_table 1 \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--infile_type iqtree \
--foreground foreground.txt \
--fg_stem_only yes \
--num_simulated_site 5000 \
--convergence_intensity_factor 100 \
--background_omega 0.1 \
--foreground_omega 0.1 \
--tree_scaling_factor 5 \
--convergent_amino_acids random1 \
--num_partition 100

# Run IQ-TREE
iqtree \
-s simulate.fa \
-te tree.nwk \
-m ECMK07 \
--seqtype CODON1 \
--threads-max 4 \
--ancestral \
--rate \
--redo

# Run csubst analyze
csubst analyze \
--codon_table 1 \
--alignment_file simulate.fa \
--rooted_tree_file tree.nwk \
--infile_type iqtree \
--max_arity 2 \
--foreground foreground.txt \
--fg_stem_only yes \
--force_exhaustive yes \
--asrv each \
--nslots 4

```