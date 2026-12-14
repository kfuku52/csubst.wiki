# CSUBST Wiki

CSUBST analyzes **molecular convergence**. Given a codon alignment and
a rooted gene tree, it identifies branches that independently acquired
the same amino acid at the same site. You can compare the amount of
convergence with a model prediction, inspect the sites involved and
map them onto a protein structure.

## Where to start

- **New to CSUBST?** Follow the [typical workflow](https://github.com/kfuku52/csubst/wiki/Typical-workflow)
  to analyze phosphoglycerate kinase (PGK) genes from vertebrates.
  The [example datasets](https://github.com/kfuku52/csubst/wiki/csubst-dataset) include the sequences,
  tree and file defining the branches of interest.
- **Analyzing your own gene?** [Prepare the alignment and rooted tree](https://github.com/kfuku52/csubst/wiki/Preparing-CSUBST-inputs)
  and [define the foreground](https://github.com/kfuku52/csubst/wiki/Foreground-specification) if you have
  particular lineages in mind.
- **Reading a result?** Start with the [branch combination table](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-analyze)
  and check [which sites contribute to the estimate](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site).

This Wiki follows the current source. Historical examples identify
the settings used at the time. See the [installation guide](https://github.com/kfuku52/csubst/wiki/Installation-and-test-run)
for differences between GitHub releases and Bioconda builds.

## Setting up

[Installation and test run](https://github.com/kfuku52/csubst/wiki/Installation-and-test-run)

[Dependency](https://github.com/kfuku52/csubst/wiki/Dependency)

[Preparing CSUBST inputs](https://github.com/kfuku52/csubst/wiki/Preparing-CSUBST-inputs)

## CSUBST commands

- [csubst dataset](https://github.com/kfuku52/csubst/wiki/csubst-dataset): generate bundled example datasets
- [csubst download](https://github.com/kfuku52/csubst/wiki/csubst-download): prepare VESM-35M and 3Di predictor models, with resource-specific validation and offline checks
- [csubst doctor](https://github.com/kfuku52/csubst/wiki/csubst-doctor): validate inputs and inferred IQ-TREE paths
- [csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search): calculate convergence statistics (`csubst analyze` is a legacy alias)
- [csubst scan](https://github.com/kfuku52/csubst/wiki/csubst-scan): list foreground recurrent amino-acid/state substitutions with rate-enrichment tests
- [csubst inspect](https://github.com/kfuku52/csubst/wiki/csubst-inspect): write branch maps, tree plots, alignments, and ancestral-state plots
- [csubst sites](https://github.com/kfuku52/csubst/wiki/csubst-sites): inspect site-wise substitution patterns (`csubst site` is a legacy alias)
- [csubst simulate](https://github.com/kfuku52/csubst/wiki/csubst-simulate): simulate codon alignments under convergent scenarios
- [csubst benchmark](https://github.com/kfuku52/csubst/wiki/csubst-benchmark): compare `csubst search` settings on the same input
- [csubst benchmark-plot](https://github.com/kfuku52/csubst/wiki/csubst-benchmark-plot): plot and summarize benchmark outputs

## Search guides

[Joint endpoint posterior probabilities](https://github.com/kfuku52/csubst/wiki/Joint-endpoint-posteriors) — the default estimator in CSUBST 1.16.0, migration and interpretation

[Foreground specification](https://github.com/kfuku52/csubst/wiki/Foreground-specification)

[Effects of alignment filtering](https://github.com/kfuku52/csubst/wiki/Effects-of-alignment-filtering) — how missing codons and invariant sites affect observed and expected counts

[Choosing a codon model](https://github.com/kfuku52/csubst/wiki/Choosing-a-codon-model) — how the IQ-TREE model affects expected counts and ωC, and why the default includes GY0K

[Codon frequency estimation](https://github.com/kfuku52/csubst/wiki/Codon-frequency-estimation)

[Choosing an expectation model](https://github.com/kfuku52/csubst/wiki/Choosing-an-expectation-model) — compare codon-model and urn expectations using the same IQ-TREE fit

[Interpreting output files of `csubst search`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-analyze)

[Interpreting extreme ωC values](https://github.com/kfuku52/csubst/wiki/Interpreting-extreme-omegaC-values) — diagnose sparse counts, infinite ratios and missing estimates

[Statistical significance of molecular convergence](https://github.com/kfuku52/csubst/wiki/Statistical-significance-of-molecular-convergence) — choose a test for a branch pair, a foreground or a higher-order search

[Analysis of higher-order convergence](https://github.com/kfuku52/csubst/wiki/Analysis-of-higher-order-convergence)

[Parallel processing and performance tuning](https://github.com/kfuku52/csubst/wiki/Parallel-processing-and-performance-tuning)

[Structural alphabet predictors](https://github.com/kfuku52/csubst/wiki/Structural-alphabet-predictors)

[PCA of recoding schemes and 3Di predictors](https://github.com/kfuku52/csubst/wiki/Recoding-PCA)

[ESM3Di CPU/GPU benchmark](https://github.com/kfuku52/csubst/wiki/ESM3Di-CPU-GPU-benchmark)

[Benchmarking search settings](https://github.com/kfuku52/csubst/wiki/Benchmarking-search-settings)

## Site inspection and structures

[Interpreting output files of `csubst sites`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site)

[`csubst sites` modes](https://github.com/kfuku52/csubst/wiki/csubst-site-modes)

[Mapping convergent substitutions on protein structures](https://github.com/kfuku52/csubst/wiki/Mapping-convergent-substitutions-on-protein-structures)

[Inspecting spurious convergence using `csubst sites`](https://github.com/kfuku52/csubst/wiki/Inspecting-spurious-convergence-using-csubst-site)

## Simulation and inspection

[Simulating molecular convergence](https://github.com/kfuku52/csubst/wiki/Simulating-molecular-convergence)

[Inspect outputs and ancestral state tree plots](https://github.com/kfuku52/csubst/wiki/Ancestral-state-tree-plots)

## Misc

[How *ω* and *ω<sub>C</sub>* are different](https://github.com/kfuku52/csubst/wiki/How-%CF%89-and-%CF%89_C-are-different)

[FAQ](https://github.com/kfuku52/csubst/wiki/FAQ)
