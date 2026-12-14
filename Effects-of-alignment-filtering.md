# Effects of alignment filtering

A column in a codon alignment can look uninformative because every
sequence has the same codon there. Yet a model of sequence evolution
can still predict a small chance of independent changes at that site.
Removing the column can therefore change how much convergence you
expect, even when it has little effect on how much you observe.

[`csubst search`](https://github.com/kfuku52/csubst/wiki/csubst-search) keeps all alignment columns
by default (`--drop_invariant_tip_sites no`). Before filtering,
distinguish three decisions. You can trim a whole column before fitting
the model, mark a codon as missing in one sequence, or exclude a site
when CSUBST calculates convergence. Each affects a different part of
the analysis.

## Decide which sites belong in the analysis

| Decision | What changes |
| --- | --- |
| Trim columns before IQ-TREE | The alignment used to fit the model changes. Rates, branch lengths and ancestral probabilities can change at sites you keep. Save a map back to the original coordinates. |
| Mask a missing codon as `NNN` or align a gap as `---` | The tip provides no state information for that codon. Other tips can still inform the same site. |
| Use `--drop_invariant_tip_sites tip_invariant` | In a codon search, exclude sites with identical unambiguous codons across nonmissing tips, including sites with just one observed tip. Synonymous differences count as variation. |
| Use `--drop_invariant_tip_sites zero_sub_mass` | Exclude sites where support for both nonsynonymous and synonymous substitutions is at or below the numerical tolerance on every analyzed branch. CSUBST checks this before applying the probability cutoff `--min_sub_pp`. |

Start with homologous, in-frame codons. Correct alignment errors during
[input preparation](https://github.com/kfuku52/csubst/wiki/Preparing-CSUBST-inputs). With
[joint endpoint probabilities](https://github.com/kfuku52/csubst/wiki/Joint-endpoint-posteriors), partially
ambiguous codons can still restrict which states are possible. A branch
whose entire child subtree lacks data at a site is ineligible there.
Two columns with the same number of observed tips can therefore inform
different branches. In `csubst_cb_2.tsv`, `N_eligible_count` and
`S_eligible_count` give the numbers of sites available for estimating
nonsynonymous (N) and synonymous (S) changes for each branch pair.

## What did the excluded columns contribute?

The [phosphoglycerate kinase (PGK) example](https://github.com/kfuku52/csubst/wiki/csubst-dataset)
contains 33 vertebrate sequences aligned over 417 codons. The supplied
foreground file selects two branches of the rooted gene tree. Branch
23 leads to one opossum gene copy and branch 51 leads to the common
ancestor of eight placental mammal sequences.

For this pair, `any2spe` counts changes at the same site to the same
amino acid (N) or synonymous changes to the same codon (S). Observed
counts (OCN and OCS) sum support for these changes across sites.
Expected counts (ECN and ECS) come from the fitted codon model.

The site filter report holds the model fixed and splits each count
into contributions from the sites that `tip_invariant` would keep
and the sites it would remove.

| Partition | Codons | OCN | OCS | ECN | ECS |
| --- | ---: | ---: | ---: | ---: | ---: |
| All | 417 | 5.061979 | 11.869400 | 0.355328 | 10.278897 |
| Retained | 402 | 5.061979 | 11.869395 | 0.348054 | 10.255425 |
| Excluded | 15 | 3.65 × 10⁻¹² | 0.000005 | 0.007273 | 0.023472 |

The 15 excluded sites account for almost none of the observed changes,
yet they contribute **2.0% of ECN** and **0.23% of ECS**. Removing
them increases `dNC = OCN / ECN` proportionally more than it increases
`dSC = OCS / ECS`. In a separate filtered run, the convergence ratio
`ωC = dNC / dSC` rises from **12.337 to 12.566**. The other filter,
`zero_sub_mass`, retains all 417 sites and leaves the ratio at 12.337.

The report measures what each group of sites contributed to the
original fit. A separate filtered run shows how the final estimate
changes. These answers can differ if filtering rescales branch lengths
or changes the relative weights of retained sites in an
[urn model](https://github.com/kfuku52/csubst/wiki/Choosing-an-expectation-model).

## Reproduce the PGK comparison

Start in an empty directory with IQ-TREE on your path. The example used
CSUBST 1.19.10 and IQ-TREE 3.1.4. The three searches reuse one IQ-TREE
fit, so this comparison isolates CSUBST site selection after fitting.

```bash
csubst dataset --name PGK
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --site_filter_report yes --outdir audit
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --drop_invariant_tip_sites tip_invariant --outdir filtered
csubst search --alignment_file alignment.fa.gz --rooted_tree_file tree.nwk \
  --foreground foreground.txt --random_seed 1729 \
  --iqtree_model ECMK07_GY0K+F+R4 --iqtree_outdir fit_pgk \
  --float_digit 12 --drop_invariant_tip_sites zero_sub_mass --outdir zero
```

Use `--site_filter_report yes` on the all-site codon-model search with
branch-combination output enabled. In `audit/`, `csubst_site_filter.json`
records the criteria and tolerance. `csubst_site_filter_sites.tsv` lists
the masks by 1-based codon position in the supplied alignment.
Read the fixed contributions before pseudocounts or long-tail calibration
and compare them to the three final ratios as follows.

```python
import pandas as pd

counts = pd.read_csv("audit/csubst_site_filter_counts_2.tsv", sep="\t")
pair = counts.query("branch_id_1 == 23 and branch_id_2 == 51")
print(pair.filter(regex="criterion|partition|num_sites|any2spe").to_string(index=False))
for folder in ["audit", "filtered", "zero"]:
    pairs = pd.read_csv(f"{folder}/csubst_cb_2.tsv", sep="\t")
    print(folder, pairs.set_index(["branch_id_1", "branch_id_2"]).at[(23, 51), "omegaCany2spe"])
```

For higher orders, also report which combinations appeared in only one
search. The diagnostic covers combinations reached by the all-site run.
See [site selection and convergence counts](https://github.com/kfuku52/csubst/blob/master/docs/SITE_FILTERING.md)
for details, including structural 3Di masks.

## Repeat the filter in simulations

A [four-tip pilot](https://github.com/kfuku52/csubst/blob/29a528e31bacceda8e39605212f33f09aa283e8a/reports/scientific_review_20260910/SITE_FILTER_IMPLEMENTATION.md#limited-null-pilot)
repeated ancestral inference and site selection for one prespecified
pair under a known four-codon model. With 12 sites, posterior estimates,
`any2any` (paired changes regardless of destination) and a symmetric
pseudocount of 1, the study applied the same filter to the reference
and test alignments. At the 5% level, the test rejected the null in
10 of 200 replicates with all sites, 11 with `tip_invariant` and 10
with `zero_sub_mass`.

With just two sites, `tip_invariant` left no test in 12/200 posterior
replicates. These remained in the denominator. The pilot used known
parameters and a fixed pair. For a new study, repeat the actual
filtering, fitting and selection steps in the null simulations and
record how often no test is possible.
