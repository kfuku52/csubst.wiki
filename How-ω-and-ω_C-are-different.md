# How ω and ω<sub>C</sub> differ

Two branches can accumulate amino acid changes at similar rates while
changing at entirely different sites. Conversely, a few substitutions
on each branch can include several changes to the same amino acids at
the same sites. These are different properties of sequence evolution.

| Statistic | Unit in a branch analysis | What it measures |
| --- | --- | --- |
| ω (dN/dS or K<sub>A</sub>/K<sub>S</sub>) | One branch | The rate of nonsynonymous substitution relative to synonymous substitution |
| ω<sub>C</sub> (dNC/dSC) | Two or more independent branches | The excess of convergent amino acid changes relative to synonymous convergence, after accounting for their expected counts |

For example, if two branches both acquire serine at the same site,
that site contributes to amino acid convergence. Changes on the same
two branches at different sites can contribute to each branch's dN
without contributing to convergence between them.

The use of synonymous substitutions as a reference for protein evolution
goes back to [Miyata & Yasunaga (1980)](https://doi.org/10.1007/BF01732067)
and [Perler et al. (1980)](https://doi.org/10.1016/0092-8674(80)90641-8).
CSUBST applies a related comparison to substitutions shared by branches.
See [a worked calculation of ω<sub>C</sub>](https://github.com/kfuku52/csubst/wiki/Interpreting-extreme-omegaC-values).

<img width="490" alt="image" src="https://user-images.githubusercontent.com/19270515/228562958-0aa8f900-84fa-4c3c-bb87-3eca5159a15c.png">

In simulations reported by [Fukushima & Pollock (2023)](https://doi.org/10.1038/s41559-022-01932-7),
varying ω from 0.1 to 5 had little effect on the estimated ω<sub>C</sub>
under the conditions tested.

<img width="602" alt="image" src="https://user-images.githubusercontent.com/19270515/228564625-6e4179b4-6ba3-457c-891f-74685d73c5e1.png">
