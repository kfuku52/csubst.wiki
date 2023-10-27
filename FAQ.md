### Can a species tree be used for genome-wide analysis instead of gene trees?

The use of gene trees is recommended; however, utilizing a species tree is also permissible, under the condition that the analysis is limited to single-copy genes and orthogroups with lineage-specific duplications are not the focus of the study. It is also important to be aware that discordance in gene trees may adversely affect the outcomes if a species tree is used, although CSUBST is designed to mitigate such artifacts.

### Is the branch length significant in an input tree?

In CSUBST, branch lengths undergo recalculation, allowing for the use of any trees as long as their topology is accurate and tip labels match sequence names in the input codon alignment.

### I am encountering "ω<sub>C</sub> = Inf" in many branch pairs. Are these actual results?

Yes, these are indeed actual estimates and not a result of any bug. The occurrence of very large *ω<sub>C</sub>* values is common in branch combinations where one or more branches have undergone only a small number of substitutions, resulting in no or a very small number of observed synonymous and nonsynonymous convergence (*O<sub>C</sub><sup>S</sup>*) and *O<sub>C</sub><sup>N</sup>*): e.g., 0.001 in posterior probability. Even if *ω<sub>C</sub>* is very large, such convergence, like those with only 0.001 nonsynonymous convergence over the entire protein (*O<sub>C</sub><sup>N</sup>*), should not be considered biologically significant. This is because, in all likelihood, there is a 99.9% chance that there are no actual convergent substitutions. Typically, branch combinations of this nature are excluded by applying an *O<sub>C</sub><sup>N</sup>* cutoff. We recommend using this cutoff in conjunction with an *ω<sub>C</sub>* cutoff, as suggested in [Fukushima & Pollock (2023)](https://www.nature.com/articles/s41559-022-01932-7).

### Is there any way to characterize site-wise substitution/convergence?

The `--s`, `--bs`, or `--cs` option may be useful. They produce site-wise total posteriors of substitutions (`--s`), site-wise total posteriors of paired substitutions (`--cs`), or site-wise posteriors of substitutions in individual branches (`--bs`).

### The values displayed in CSUBST outputs like csubst_cb_2.tsv appear unreasonably high when viewed in Excel. What could be the issue?

CSUBST utilizes a dot (`.`) as the decimal separator. However, if your Excel is configured for a language that uses a comma (`,`) as the decimal separator, the values may be displayed incorrectly on your screen.
