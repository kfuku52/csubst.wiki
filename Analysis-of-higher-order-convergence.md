Analyzing higher-order convergence (i.e., convergence on more than two branches) is difficult, largely because of the exponential increase of branch combinations. To overcome this problem, CSUBST efficiently limits the higher-order search space by a branch-and-bound algorithm following the exhaustive search of branch pairs. In this example, we will analyze convergently evolved PEPC genes that are important for C4 photosynthesis.
<img width="669" alt="image" src="https://user-images.githubusercontent.com/19270515/159524983-1f8937fc-3b6a-49bb-ae7b-894167485f91.png">

## Exhaustive pairwise analysis followed by higher-order branch-and-bound search
By `--max_arity 10`, CSUBST will search combinations of up to 10 branches if there are any combinations that satisfy the threshold of ω<sub>C</sub><sup>any→spe</sup> and other statistics specified by `--cutoff_stat`. In this dataset and setting, combinations of up to 6 branches are identified. With 1 CPU, this analysis took ca. 1,000 sec on my laptop. 

```
# Obtain an example dataset
csubst dataset --name PEPC

# Run csubst analyze
csubst analyze \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt \
--fg_exclude_wg no \
--cutoff_stat 'Nany2spe,2.0|omega_any2spe,5.0' \
--max_arity 10
```

## Foreground-only pairwise analysis followed by higher-order branch-and-bound search
If you want to exclusively focus on the foreground lineages, `--exhaustive_until 1` should do the trick. With 1 CPU, this analysis took ca. 200 sec on my laptop. 

```
# Obtain an example dataset
csubst dataset --name PEPC

# Run csubst analyze
csubst analyze \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt \
--fg_exclude_wg no \
--cutoff_stat 'Nany2spe,2.0|omega_any2spe,5.0' \
--max_arity 10 \
--exhaustive_until 1
```
## Higher-order exhaustive search
If you want to run an exhaustive search even for higher-order combinations, increase `--exhaustive_until`. However, it should already be difficult to complete the analysis in the combination of `4` or `5`.
```
# Obtain an example dataset
csubst dataset --name PEPC

# Run csubst analyze
csubst analyze \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt \
--fg_exclude_wg no \
--cutoff_stat 'Nany2spe,2.0|omega_any2spe,5.0' \
--max_arity 10 \
--exhaustive_until 1
```