## Rooted tree

### Phylogenetic analysis
Phylogenetic trees obtained by ML, Bayes, NJ, or other methods can be used as input for CSUBST. Phylogenetic analysis software, such as [IQ-TREE](https://iqtree.github.io/), [RAxML-NG](https://github.com/amkozlov/raxml-ng), and [PhyloBayes](https://www.atgc-montpellier.fr/phylobayes/), usually returns an unrooted Newick tree, so subsequent tree rooting will be necessary.

### Tree rooting
Unrooted trees can be rooted by several methods including midpoint rooting, the minimal ancestor deviation ([MAD](https://www.nature.com/articles/s41559-017-0193)), [outgroup rooting](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7149615/#:~:text=Outgroup%20Rooting,-There%20are%20several&text=Outgroup%20method%20assumes%20that%20one,2011%2C%20Williams%2C%202014), rootstrapping with non-reversible models (e.g., [IQ-TREE](https://iqtree.github.io/doc/Rootstrap)), and phylogeny reconciliation (e.g., [GeneRax](https://github.com/BenoitMorel/GeneRax) and [NOTUNG](http://www.cs.cmu.edu/~durand/Lab/Notung/)). Reconciliation-based methods are recommended if a species tree is available. [NWKIT](https://github.com/kfuku52/nwkit) supports MAD, ND (minimum-variance), midpoint, and outgroup rooting.

## In-frame codon alignment

### Extracting coding sequences from transcripts
Transcripts (i.e., mRNA) contain both protein-coding sequences (CDSs) and untranslated regions (UTRs), and the former should be extracted for CSUBST. The code below shows an example of how [SeqKit](https://bioinf.shenwei.me/seqkit/) and [CDSKIT](https://github.com/kfuku52/cdskit) can be combined to extract the longest ORF candidates from a transcriptome assembly by [Trinity](https://github.com/trinityrnaseq/trinityrnaseq/wiki) containing isoforms. Here, `cdskit longestorf` performs six-frame scanning and returns one longest ORF candidate per transcript. Note that `cdskit aggregate -x "-i"` collapses isoforms by sequence names.
```
seqkit rmdup --by-seq "Trinity.fasta" \
| cdskit longestorf --codontable 1 \
| cdskit pad \
| seqkit sort --by-name \
| cdskit aggregate -x "\-i[0-9].*" \
> "longest_orf.fa"
```
### Padding truncated sequences with Ns
The complete CDSs, which start with a start codon and end with a stop codon, are ideal, but truncated CDSs are still analyzable. The code below shows how [`cdskit pad`](https://github.com/kfuku52/cdskit) can make truncated sequences in-frame and how `cdskit mask` can replace ambiguous/stop codons with `NNN`.
```
cdskit pad --codontable 1 --seqfile "longest_orf.fa" \
| cdskit mask --codontable 1 --outfile "longest_orf.inframe.fa"
```
### Generating codon alignments
With unaligned codon sequences and aligned protein sequences as input, in-frame codon alignments can be obtained with [`cdskit backalign`](https://github.com/kfuku52/cdskit/wiki/cdskit-backalign).

```
cdskit translate \
--seqfile cds.unaligned.fasta \
--outfile pep.unaligned.fasta \
--codontable 1

mafft \
--auto \
--amino \
pep.unaligned.fasta \
> pep.aligned.fasta

cdskit backalign \
--seqfile cds.unaligned.fasta \
--aa_aln pep.aligned.fasta \
--outfile cds.aligned.fasta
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
CSUBST handles gaps and ambiguous codons as missing data, and by default it internally drops codon sites that are invariant across non-missing tips (`--drop_invariant_tip_sites tip_invariant`). Whether a sparsely observed site is informative for convergence depends on where the observed sequences occur in the tree and which branches are analyzed, rather than on a fixed minimum number of OTUs.

As an optional conservative preprocessing step, sites observed unambiguously in fewer than four OTUs can still be removed with [`cdskit hammer`](https://github.com/kfuku52/cdskit) to reduce runtime and memory usage:

```
cdskit hammer \
--seqfile cds.aligned.trimmed.fasta \
--outfile cds.aligned.further_trimmed.fasta \
--codontable 1 \
--nail 4
```
