**CSUBST** can simulate codon evolution along the rooted tree in `--rooted_tree_file` with convergence in the taxa speficied by `--foreground`. Parameters such as codon frequencies are estimated from `--alignment_file`. Before using `csubst simulate`, please make sure to install **pyvolve**, which is not automatically installed with CSUBST.

## Usage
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

## Input tree (`tree.nwk`, foreground lineages in color)
<img width="446" alt="image" src="https://user-images.githubusercontent.com/19270515/159277502-88d6a439-37b2-438a-801e-b3ee55a54555.png">

## Input alignment (`alignment.fa`)
<img width="1310" alt="image" src="https://user-images.githubusercontent.com/19270515/159277860-1c1688b7-b5aa-4b9e-9dbc-059d438ea3e6.png">

## Simulated alignment (`simulate.fa`)


## Convergence metrics in the foreground branches (`csubst_cb_2.tsv`, `is_fg=="Y"`)
