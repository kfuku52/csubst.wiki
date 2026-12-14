## Overview

A codon model assigns each codon an equilibrium frequency, its expected
proportion over a long period of evolution under the model. These
frequencies affect which changes the model predicts. To reproduce a
search, CSUBST needs the frequencies used in the original IQ-TREE fit.

The files to keep depend on the [codon model](https://github.com/kfuku52/csubst/wiki/Choosing-a-codon-model).
In particular, two models with `+F` in their names can differ in how
CSUBST recovers their fitted frequencies.

## The default search model

For `ECMK07_GY0K+F+R4`, keep the matching IQ-TREE checkpoint (`.ckp.gz`)
and verbose log. CSUBST uses the checkpoint's fitted codon frequencies
when available, or the full-precision frequencies in the verbose log.
If IQ-TREE 3 omits frequencies from the report, CSUBST counts fully
resolved sense codons to check the fitted frequencies for this model.
See [Choosing a codon model](https://github.com/kfuku52/csubst/wiki/Choosing-a-codon-model)
for how the model affects convergence estimates.

## Frequency source priority

For other empirical models such as `ECMK07+F+R4`, CSUBST follows these steps.

1. Parse codon `pi(...)` values from the IQ-TREE `.iqtree` report.
2. If codon `pi(...)` values are unavailable in IQ-TREE 3 output, estimate
   frequencies from the input codon alignment.

## Alignment-based empirical estimation

For the ordinary `+F` fallback outside the hybrid model, CSUBST reads
the alignment in frame, converts `U` to `T` and skips missing or undefined
codons. It splits counts for IUPAC ambiguities equally among compatible
codons and normalizes the frequencies to sum to 1.

## Notes

- This fallback keeps codon-model workflows robust when IQ-TREE 3 output does
  not include codon `pi(...)` entries.
- If codon frequency parsing fails in IQ-TREE 2 output, CSUBST raises an error
  instead of using this fallback.

## References

- [Minh BQ et al. (2020) IQ-TREE 2: New models and efficient methods for phylogenetic inference in the genomic era. Molecular Biology and Evolution 37:1530-1534. DOI:10.1093/molbev/msaa015](https://doi.org/10.1093/molbev/msaa015)
- [Cornish-Bowden A (1985) Nomenclature for incompletely specified bases in nucleic acid sequences: recommendations 1984. Nucleic Acids Research 13:3021-3030. DOI:10.1093/nar/13.9.3021](https://doi.org/10.1093/nar/13.9.3021)
