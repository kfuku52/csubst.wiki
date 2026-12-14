# Preparing CSUBST inputs

A convergence analysis needs two files describing the same set of
gene sequences. The **codon alignment** in FASTA format tells CSUBST
which positions to compare. The **rooted gene tree** in Newick format
tells it which branches connect ancestors to descendants. Each sequence
identifier must match a tip label in the tree.

If you want to compare particular lineages, also prepare a
[foreground file](https://github.com/kfuku52/csubst/wiki/Foreground-specification). Use [`csubst doctor`](https://github.com/kfuku52/csubst/wiki/csubst-doctor)
to check the files together. The [example datasets](https://github.com/kfuku52/csubst/wiki/csubst-dataset)
show how the names match across files.

## Rooted tree

### Phylogenetic analysis

CSUBST accepts trees estimated by maximum likelihood, Bayesian
inference, neighbor joining and other methods. Check the rooting of
trees exported by [IQ-TREE](https://iqtree.github.io/),
[RAxML-NG](https://github.com/amkozlov/raxml-ng) or
[PhyloBayes](https://pbil.univ-lyon1.fr/software/phylobayes/).
If the tree is unrooted, choose a root before running CSUBST.

### Tree rooting

Unrooted trees can be rooted by several methods including midpoint rooting, the minimal ancestor deviation ([MAD](https://www.nature.com/articles/s41559-017-0193)), [outgroup rooting](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7149615/#:~:text=Outgroup%20Rooting,-There%20are%20several&text=Outgroup%20method%20assumes%20that%20one,2011%2C%20Williams%2C%202014), rootstrapping with non-reversible models (e.g., [IQ-TREE](https://iqtree.github.io/doc/Rootstrap)), and phylogeny reconciliation (e.g., [GeneRax](https://github.com/BenoitMorel/GeneRax) and [NOTUNG](http://www.cs.cmu.edu/~durand/Lab/Notung/)). Reconciliation-based methods are recommended if a species tree is available. [NWKIT](https://github.com/kfuku52/nwkit) supports MAD, ND (minimum-variance), midpoint, and outgroup rooting.

## In-frame codon alignment

### Extracting coding sequences from transcripts

Transcripts (i.e., mRNA) contain both protein-coding sequences (CDSs) and untranslated regions (UTRs), and the former should be extracted for CSUBST. The code below shows an example of how [SeqKit](https://bioinf.shenwei.me/seqkit/) and [CDSKIT](https://github.com/kfuku52/cdskit) can be combined to extract the longest ORF candidates from a transcriptome assembly by [Trinity](https://github.com/trinityrnaseq/trinityrnaseq/wiki) containing isoforms. Here, `cdskit longestorf` performs six-frame scanning and returns one longest ORF candidate per transcript. The aggregation pattern below removes the `_i<number>` isoform suffix when grouping standard [Trinity identifiers](https://github.com/trinityrnaseq/trinityrnaseq/wiki/Output-of-Trinity-Assembly), such as `TRINITY_DN1000_c115_g5_i1`. Adjust the pattern if you renamed the transcripts.
```
seqkit rmdup --by-seq "Trinity.fasta" \
| cdskit longestorf --codon_table 1 \
| cdskit pad \
| seqkit sort --by-name \
| cdskit aggregate -x '_i[0-9]+.*$' \
> "longest_orf.fa"
```
### Padding truncated sequences with Ns
The complete CDSs, which start with a start codon and end with a stop codon, are ideal, but truncated CDSs are still analyzable. The code below shows how [`cdskit pad`](https://github.com/kfuku52/cdskit) can make truncated sequences in-frame and how `cdskit mask` can replace ambiguous/stop codons with `NNN`.
```
cdskit pad --codon_table 1 --seq_file "longest_orf.fa" \
| cdskit mask --codon_table 1 --out_file "longest_orf.inframe.fa"
```
### Generating codon alignments
With unaligned codon sequences and aligned protein sequences as input, in-frame codon alignments can be obtained with [`cdskit backalign`](https://github.com/kfuku52/cdskit/wiki/cdskit-backalign).

```
cdskit translate \
--seq_file cds.unaligned.fasta \
--out_file pep.unaligned.fasta \
--codon_table 1

mafft \
--auto \
--amino \
pep.unaligned.fasta \
> pep.aligned.fasta

cdskit backalign \
--seq_file cds.unaligned.fasta \
--aa_aln pep.aligned.fasta \
--out_file cds.aligned.fasta
```

### Trimming poorly aligned codon sites
CSUBST treats codon gaps (`---`) and fully ambiguous codons (`NNN`) as missing data and masks unsupported ancestral branch-site states internally. Therefore, alignment columns do not need to be removed merely because they contain gaps.

Genuinely unreliable or poorly aligned codon sites can optionally be removed to reduce the runtime and memory usage of IQ-TREE and CSUBST. This processing can be done with [TrimAl](https://trimal.cgenomics.org/) or [ClipKIT](https://github.com/JLSteenwyk/ClipKIT). Here is an example with TrimAl, but ClipKIT can also do the equivalent task in combination with [`cdskit backtrim`](https://github.com/kfuku52/cdskit/wiki).

```
trimal \
-in pep.aligned.untrimmed.fasta \
-backtrans cds.unaligned.untrimmed.fasta \
-out cds.aligned.trimmed.fasta \
-ignorestopcodon \
-automated1
```

Use a full-length codon alignment when the complete protein context or original residue coordinates are needed. In particular, do not remove alignment columns when using VESM-35M with `csubst sites`. A full-length CDS alignment is also required for 3Di analysis via `--full_cds_alignment_file`. For protein-structure search or mapping, using a full-length alignment preserves the complete search query and residue-coordinate context.

### Further optional trimming of sparsely observed sites
CSUBST keeps all columns by default (`--drop_invariant_tip_sites no`).
Whether a sparsely observed site informs a branch pair depends on where
the observed tips occur in the tree. Even a site with identical observed
codons can contribute to expected convergence. See
[Effects of alignment filtering](https://github.com/kfuku52/csubst/wiki/Effects-of-alignment-filtering)
to measure what the optional `tip_invariant` and `zero_sub_mass` filters remove.

If your analysis requires at least four unambiguously observed OTUs per site,
[`cdskit hammer`](https://github.com/kfuku52/cdskit) can remove sparser
columns before fitting the model. Save the original alignment and a map of
the retained positions for downstream site comparisons.

```
cdskit hammer \
--seq_file cds.aligned.trimmed.fasta \
--out_file cds.aligned.further_trimmed.fasta \
--codon_table 1 \
--nail 4
```
