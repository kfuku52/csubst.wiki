**csubst** produces different sets of output files depending on input parameters.

## csubst_b.tsv

## csubst_bs.tsv

## csubst_cb_N.tsv
**cb** stands for **c**ombinations of **b**ranches. **N** is the number of branches in a combination.
csubst_cb_2.tsv looks like this.
branch_id_1 | branch_id_2 | Sany2any | Sspe2any | Sany2spe | Sspe2spe | Nany2any | Nspe2any | Nany2spe | Nspe2spe | dist_node_num | dist_bl | S_sub_1 | N_sub_1 | S_sub_2 | N_sub_2 | S_sub_pattern_id | N_sub_pattern_id | ENany2any | ENspe2any | ENany2spe | ENspe2spe | ESany2any | ESspe2any | ESany2spe | ESspe2spe | ENany2dif | ESany2dif | omega_any2any | omega_any2spe | omega_any2dif | NCoD | SCoD | NCoDoSCoD | S_linreg_residual | N_linreg_residual | fg_branch_num | is_foreground
-- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | --
0 | 1 | 5 | 5 | 3 | 3 | 1 | 1 | 0 | 0 | 4 | 0.7513 | 31 | 21 | 12 | 2 | 0 | 0 | 0.2592 | 0.0185 | 0.0247 | 0.0062 | 0.1543 | 0.0926 | 0.0679 | 0.0679 | 0.2345 | 0.0864 | 0.119 | 0 | 0.1842 | 0 | 1.5 | 0 | 0.494 | -0.3421 | 0 | N
0 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 0.2899 | 31 | 21 | 15 | 13 | 1 | 1 | 1.6957 | 0.0994 | 0.118 | 0.0311 | 0.118 | 0.0621 | 0.0435 | 0.0311 | 1.5776 | 0.0745 | inf |   | inf | 0 |   |   | 0 | -0.6842 | 1 | N
0 | 3 | 3 | 2 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 0.7513 | 31 | 21 | 11 | 4 | 2 | 2 | 0.5185 | 0.0062 | 0.0247 | 0.0062 | 0.1481 | 0.0556 | 0.0494 | 0.0247 | 0.4938 | 0.0988 | 0.0952 | inf | 0 | inf | 0 | inf | -1.5036 | 0.6579 | 0 | N

- **branch_id_***: Unique branch IDs. The numbering is consistent for trees with the same topology and leaf labels. 
- **Sany2any** to **Nspe2spe**: Number of combinatorial substitutions.
  - **S/N**: **S** for synonymous substitutions and **N** for nonsynonymous substitutions.
  - **any/spe/dif**: Substitutions from/to **any** codons, **spe**cific codons, or **dif**ferent codons among **branch_id_N**.
  - e.g., Nany2spe means the number of substitutions from any **anc**estral codons to(**2**) the **spe**cific codons, namely, convergent nonsynonymous substitutions.
  - *any2any is so-called "paired substitutions", which can be further categorized into "convergent substitutions" (*any2spe) and "divergent substitutions" (*any2dif).
  - Number of divergent nonsynonymous substitutions (Nany2dif) can be calculated by Nany2any - Nany2spe.
  - *spe2spe is strictly parallel substitutions.
- **dist_node_num**: Number of nodes between branches. When combinations of 3+ branches are analyzed, the maximum of pairwise distances is reported.
- **dist_bl**: Total branch length between branches. When combinations of 3+ branches are analyzed, the maximum of pairwise distances is reported.
- **S_sub_***: Number of synonymous substitutions in branches (not combinatorial substitutions).
- **N_sub_***: Number of nonsynonymous substitutions in branches (not combinatorial substitutions).
- **S_sub_pattern_id**: (future deprecation)
- **N_sub_pattern_id**: (future deprecation)
- **ENany2any** to **ESany2dif**: Expected numbers of combinatorial substitutions. These values vary depending on --omega_method and --asrv.
- **omega_any2any**: omega values for paired substitutions
- **omega_any2spe**: omega values for convergent substitutions
- **omega_any2dif**: omega values for divergent substitutions
- **NCoD**: So-called Convergence/Divergence (or C/D) values. See [this paper](https://academic.oup.com/mbe/article/32/6/1373/1072360) for example.
- **SCoD**: C/D for synonymous substitutions
- **NCoDoSCoD**: NCoD/SCoD
- **S_linreg_residual**: Residuals of a linear regression (Sany2spe ~ Sany2any) with a zero-fixed intersect.
- **N_linreg_residual**: Residuals of a linear regression (Nany2spe ~ Nany2any) with a zero-fixed intersect. Similar linear regressions can be seen in some papers [1](https://www.pnas.org/content/106/22/8986),[2](https://www.nature.com/articles/s41559-016-0059). [This paper](https://www.nature.com/articles/s41559-020-1209-3) uses the residuals to detect excess convergence.
- **fg_branch_num**: Number of foreground branches in branch combinations. If --foreground is not set, all branches are treated as foreground.
- **is_foreground**: Whether branch combinations are foreground or not. Please note that some branch combinations are not foreground even if all branches are foreground members. This is due to some parameters, such as --fg_exclude_wg.


## csubst_cb_stats.tsv

## csubst_cbs.tsv

## csubst_s.tsv

## csubst_marginal_branch.txt

## csubst_target_branch.txt

## csubst_tree.nwk

## csubst_branch_category.pdf

## csubst_alignment_*.fa
**csubst** produces aligned fasta files from its internal data structure.
Check those files to make sure if **csubst** correctly interprets input sequences and if the specified translation table is appropriate.
