**csubst** can simulate codon evolution along the rooted tree in `tree.nwk` with convergence in the taxa listed in `foreground.txt`. Parameters such as codon frequencies are estimated from `alignment.fa`. Please make sure to install **pyvolve** to use this function.
```
# Obtain a dataset
csubst dataset --name PGK

# Run csubst simulate
csubst simulate \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt \
--num_simulated_site 500 \
--percent_convergent_site 5 \
--percent_biased_sub 90 \
--background_omega 0.2 \
--foreground_omega 5 \
--convergent_amino_acids random1

# Run csubst analyze
csubst analyze \
--alignment_file simulate.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt
```