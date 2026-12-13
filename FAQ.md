### Can a species tree be used for genome-wide analysis instead of gene trees?

The use of gene trees is recommended; however, utilizing a species tree is also permissible, under the condition that the analysis is limited to single-copy genes and orthogroups with lineage-specific duplications are not the focus of the study. It is also important to be aware that discordance in gene trees may adversely affect the outcomes if a species tree is used, although CSUBST is designed to mitigate such artifacts.

### Is the branch length significant in an input tree?

When CSUBST runs IQ-TREE, it estimates branch lengths on the supplied topology.
When existing IQ-TREE files are reused or supplied explicitly, their fitted
tree and ancestral states are used. Thus the rooted input tree primarily
specifies topology and rooting, but the branch lengths in the reconstruction
files still matter. Tip labels must match the codon alignment.

### Is CSUBST compatible with IQ-TREE 3 outputs?

CSUBST supports IQ-TREE 2.x and 3.x outputs. For some IQ-TREE 3 codon runs where `.iqtree` does not print codon `pi(...)` entries, CSUBST estimates empirical codon frequencies from the input alignment by normalized codon counts (matching IQ-TREE's `State frequencies: (empirical counts from alignment)` convention) [[Minh et al., 2020](https://doi.org/10.1093/molbev/msaa015)]. Ambiguous IUPAC nucleotide symbols are expanded over compatible codons with equal weights [[Cornish-Bowden, 1985](https://doi.org/10.1093/nar/13.9.3021)].

### I am encountering "*ω<sub>C</sub>* = Inf" in many branch pairs. Are these actual results?

An infinite or very large ratio can occur when its synonymous-rate denominator
is zero or very small. It is not, by itself, evidence for strong convergence.
Inspect `dNC*`, `dSC*`, `OCN*`, `OCS*`, and their expected counts together. A tiny
`OCNany2spe` is a small posterior expected count, not strong support for a
convergent event. Use an observed nonsynonymous-convergence cutoff together
with an *ω<sub>C</sub>* cutoff, as in
[Fukushima & Pollock (2023)](https://www.nature.com/articles/s41559-022-01932-7),
and inspect the underlying branches and sites.
See [Interpreting extreme ωC values](https://github.com/kfuku52/csubst/wiki/Interpreting-extreme-omegaC-values)
for a PGK example where a small positive synonymous count prints as `0.0000`.

### Does passing the default search cutoffs mean that convergence is significant?

The cutoffs prioritize branch combinations for further analysis. The
appropriate test depends on whether you selected a pair in advance,
defined a foreground or searched for the highest order of convergence.
See [Statistical significance of molecular convergence](https://github.com/kfuku52/csubst/wiki/Statistical-significance-of-molecular-convergence).

### Is there any way to characterize site-wise substitution/convergence?

Use `csubst sites` to inspect selected branch sets. For optional search tables,
`--s yes` sums single substitutions by site, `--bs yes` retains individual
branches, `--cs yes` sums combinatorial substitutions across the evaluated
branch sets, and `--cbs yes` retains each branch set. See
[search outputs](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-analyze)
for their different row keys and site-coordinate conventions.

### The values displayed in CSUBST outputs like `csubst_cb_2.tsv` appear unreasonably high when viewed in Excel. What could be the issue?

CSUBST utilizes a dot (`.`) as the decimal separator. However, if your Excel is configured for a language that uses a comma (`,`) as the decimal separator, the values may be displayed incorrectly on your screen.

### Why does `foreground.txt` have the same ID for all foreground genes in the PEPC test dataset?

The shared ID groups all listed genes into one foreground lineage label. For
`search`, pass `--fg_exclude_wg no` to allow comparisons among its disconnected
foreground clades, or assign separate IDs to the clades. Whether within-clade
branches are included is separately controlled by `--fg_stem_only` (default
`yes`). In `scan`, `--scan_unit_mode clade` or `stem` splits disconnected
foreground regions automatically.

### Should I list all the sequences that I want to test for convergence in `foreground.txt`?

Yes, you should list all genes of interest in `foreground.txt`. Omitting any gene can complicate the process of identifying relevant foreground branch combinations in the CSUBST output files.

### If I have 10 sequences to compare and set `--max_arity` to `10`, will `csubst_cb_10.tsv` be generated if convergence occurred among all 10 species?

`--max_arity 10` sets an upper bound; it does not guarantee a K=10 table. The
analysis concerns branches, and ancestor–descendant combinations are excluded;
sister pairs are also excluded by default (`--exclude_sister_pair yes`).
Above `--exhaustive_until`, candidate sets are built from qualifying lower-arity
results, subject to `--max_combination`. If expansion stops earlier, no K=10
table is written. A generated K=10 row need not itself pass `--cutoff_stat`:
the cutoff drives further expansion, not a final filter on every output row.

### Do all branch combinations in `csubst_cb_K.tsv` meet the convergence metrics specified by `--cutoff_stat`?

Not all branch combinations listed in `csubst_cb_K.tsv` necessarily show convergence. Only a subset of these combinations may meet the thresholds set by `--cutoff_stat`, and the file might also include non-convergent combinations. The file provides all relevant convergence metrics, allowing you to assess each branch combination individually.

### Are branch IDs consistent among trees?

CSUBST deterministically generates numerical branch IDs. Branch IDs should remain consistent across trees that share the same topology and identical leaf labels, but they may vary when these conditions are not met.

### Can CSUBST read `.fa.gz` inputs directly?

Yes. CSUBST accepts both plain FASTA files (`.fa`, `.fasta`) and gzip-compressed FASTA files (`.fa.gz`, `.fasta.gz`) for sequence/alignment inputs.

### Are epistasis and empirical omega p-value options production-stable?

Not yet. In current CLI help, epistasis-related options and `--calc_omegaC_pvalue` options are marked as **Experimental feature** and default to off unless explicitly enabled.

### How to find v0.20.17 used in Fukushima & Pollock (2023)?
The latest release is recommended for general use. If you need the legacy version v0.20.17 referenced in [Fukushima & Pollock (2023)](https://www.nature.com/articles/s41559-022-01932-7), it is available at the link below.
https://github.com/kfuku52/csubst/tree/bbe7ef7ae3c7054d462c432877ec484f3efe3351
