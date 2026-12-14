# Analysis of higher-order convergence

When three or more independent branches acquire the same amino acid at
the same site, the pattern is called **higher-order convergence**.
The number of branches in a combination is its **arity**, denoted by K.
For example, K = 2 is a pair and K = 3 is a triplet.

The example uses 71 plant phosphoenolpyruvate carboxylase (PEPC)
sequences to look for shared changes in lineages with C4 photosynthesis.
The [foreground file](https://github.com/kfuku52/csubst/wiki/Foreground-specification) identifies the
lineages of interest. Because the number of possible sets grows rapidly
with K, the default search evaluates pairs first and uses their scores
to decide which larger sets to try.

Two scores guide this decision. `OCNany2spe` estimates the number of
convergent amino acid changes. `omegaCany2spe` measures their excess
relative to the background, using synonymous changes as a reference.
See [how to interpret these scores](https://github.com/kfuku52/csubst/wiki/Interpreting-extreme-omegaC-values).

<img width="669" alt="image" src="https://user-images.githubusercontent.com/19270515/159524983-1f8937fc-3b6a-49bb-ae7b-894167485f91.png">

## Exhaustive pairwise analysis followed by higher-order branch-and-bound

With `--max_arity 10`, CSUBST will keep extending branch combinations while
eligible subsets remain. The default, `--high_order_pruning all_cutoffs`,
expands subsets that meet every cutoff (by default OCNany2spe ≥ 2 and
omegaCany2spe ≥ 5). With `ocn_bound`, the OCN minimum is sufficient for
expansion. This can recover combinations whose ωC first crosses 5 at higher
arity. The final hit criterion still requires both thresholds.
`auto` uses `ocn_bound` for a literal OCNany2spe minimum with an optional
omegaCany2spe minimum and uses `all_cutoffs` for other expressions.

Many subsets can reach a fixed OCN minimum on a long alignment or a large
tree. Once `--max_combination` fills, high-OCN subsets with low ωC can
displace subsets that meet both thresholds. Either mode can then miss hits
found by the other. In `csubst_cb_stats.tsv`, `expansion_eligible` counts
eligible subsets, `expansion_cap_dropped` counts those removed by the cap,
and `num_generated` gives the resulting number of K combinations.
A cap of 10,000 subsets can generate many more than 10,000 combinations.
`ocn_bound_pruned` counts generated rows skipped before expectation calculation.

```bash
# Obtain an example dataset
csubst dataset --name PEPC

# Run csubst search
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --iqtree_model ECMK07+F+R4 \
  --fg_exclude_wg no \
  --cutoff_stat 'OCNany2spe,2.0|omegaCany2spe,5.0' \
  --max_arity 10
```

Inspect these files in `csubst_search/`:

- `csubst_cb_2.tsv`, `csubst_cb_3.tsv`, ...
- `csubst_cb_stats.tsv`

`csubst_cb_stats.tsv` is the best place to confirm, per arity:

- whether the run was `exhaustive`, `foreground`, or `branch_and_bound`
- how many combinations were examined
- how strongly foreground combinations were enriched

## Foreground-targeted higher-order search

If you want to start the higher-order search from foreground-targeted branch
combinations instead of an exhaustive pairwise search, use
`--exhaustive_until 1` together with `--foreground`.

```bash
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --iqtree_model ECMK07+F+R4 \
  --fg_exclude_wg no \
  --cutoff_stat 'OCNany2spe,2.0|omegaCany2spe,5.0' \
  --max_arity 10 \
  --exhaustive_until 1
```

This performs a foreground-targeted search already at the pairwise level
(`K=2`) and uses those results for branch-and-bound expansion at higher arities.
It does not perform an exhaustive pairwise search. Confirm the mode for each
arity in `csubst_cb_stats.tsv`.

## Higher-order exhaustive search

If you want exhaustive search beyond pairs, raise `--exhaustive_until`.

```bash
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --iqtree_model ECMK07+F+R4 \
  --fg_exclude_wg no \
  --cutoff_stat 'OCNany2spe,2.0|omegaCany2spe,5.0' \
  --max_arity 10 \
  --exhaustive_until 3
```

This can become very expensive quickly. In practice, `csubst_cb_stats.tsv` is
the file to monitor when deciding whether the higher-order search space is still
tractable.

## Historical search-space example (PEPC)

The table below preserves the earlier PEPC analysis. Its discovered counts
depend on that run's settings and are not measurements of the current release.
Candidate counts in that analysis should not be confused with the unrestricted
binomial count of all non-root branch sets.

| K (arity) | Candidate branch combinations in the historical analysis | Convergent branch combinations discovered by the exhaustive search | Number of branch combinations analyzed by the heuristic search | Convergent branch combinations discovered by the heuristic search |
| --------- | --------------------------------- | ------------------------------------------------------------------ | -------------------------------------------------------------- | ----------------------------------------------------------------- |
| 2         | 8,308                             | 88                                                                 | -                                                              | -                                                                 |
| 3         | 307,432                           | 66                                                                 | 347                                                            | 29                                                                |
| 4         | 7,920,936                         | 21                                                                 | 34                                                             | 14                                                                |
| 5         | 152,431,180                       | ? (too many to analyze)                                            | 8                                                              | 5                                                                 |
| 6         | Not reported                     | ? (too many to analyze)                                            | 1                                                              | 1                                                                 |

Current CSUBST can calculate exact topology-only counts without enumerating
the branch combinations:

```bash
csubst inspect \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --combination_count_max_arity 10
```

`csubst_inspect/csubst_combination_count.tsv` reports unrestricted counts and
independent counts with or without sister pairs. These topology counts do not
apply foreground restrictions, missing ancestral-state exclusions, or
convergence cutoffs, so they need not equal the number evaluated by `search`.

## Practical advice

- start with `K=2` and inspect `csubst_cb_2.tsv`
- use `csubst_cb_stats.tsv` to see whether pruning is effective
- keep `--cutoff_stat` strict enough to prevent explosive growth
- use the foreground-only mode when your biological question is already
  foreground-centered
