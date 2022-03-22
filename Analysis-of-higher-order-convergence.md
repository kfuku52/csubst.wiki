Analyzing higher-order convergence (i.e., convergence on more than two branches) is difficult, largely because of the exponential increase of branch combinations. To overcome this problem, CSUBST efficiently limits the search space by a branch-and-bound algorithm coupled with the threshold of ω<sub>C</sub><sup>any→spe</sup> and other statistics specified by `--cutoff_stat`.
```
# Obtain an example dataset
csubst dataset --name PEPC

# Run csubst analyze
csubst analyze \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt \
--fg_exclude_wg no \
--max_arity 10 \
--exhaustive_until 1
```