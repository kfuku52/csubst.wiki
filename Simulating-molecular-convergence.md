**csubst** can simulate codon evolution along the rooted tree in `tree.nwk` with convergence in the taxa listed in `foreground.txt`. Parameters such as codon frequencies are estimated from `alignment.fa`. Please make sure to install **pyvolve** to use this function.
```
# Run csubst simulate
csubst simulate \
--genetic_code 1 \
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

# Run csubst analyze
csubst analyze \
--genetic_code 1 \
--iqtree_model ECMK07 \
--alignment_file simulate.fa \
--rooted_tree_file tree.nwk \
--infile_type iqtree \
--max_arity 2 \
--foreground foreground.txt \
--fg_stem_only yes \
--force_exhaustive yes \
--asrv each \
--threads 4

```