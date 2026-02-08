This page showcases typical examples of spurious convergence, that may be detected even with the high accuracy of *ω<sub>C</sub>*. These instances can be examined through the substitution patterns presented in the `csubst_site.pdf`.

## Tree + site summary plot

`csubst site --tree_site_plot yes --tree_site_plot_format png` generates a tree + site summary image (`csubst_site.tree_site.png`) together with `csubst_site.tree_site.tsv`.

- The left panel shows the phylogeny, focal clades (firebrick), internal branch IDs, and a branch-length scale bar.
- The right panel shows amino-acid states at top-ranked convergent and divergent sites.
- The labels (`Convergent sites`, `Divergent sites`) report plotted site counts and the effective threshold (`PP ≥ ...`) from `--tree_site_plot_min_prob`.

![Tree + site summary (PGK example)](tree-site-summary-pgk.png)

## Reliable pattern

<img width="659" alt="image" src="https://github.com/kfuku52/csubst/assets/19270515/106c8ca4-3f04-40f5-8fb8-4c6cda11fcda">

## Spurious case 1: Unnaturally localized convergent/divergent substitutions

This particular pattern often appears in misaligned sequences, which might include splicing variants represented inconsistently among species. Please note that the near-complete absence of synonymous convergence, which should be represented by grey bars in the 3rd panel, poses a challenge in effectively reducing false detections in these examples, even with the application of *ω<sub>C</sub>*. For further details, refer to Supplementary Text 12 in [Fukushima & Pollock (2023)](https://www.nature.com/articles/s41559-022-01932-7).

<img width="657" alt="image" src="https://github.com/kfuku52/csubst/assets/19270515/1e5e1e99-d04e-49af-9d10-fd001f29f671">

<img width="659" alt="image" src="https://github.com/kfuku52/csubst/assets/19270515/f967ece5-2112-4436-8633-345b5682ad28">
