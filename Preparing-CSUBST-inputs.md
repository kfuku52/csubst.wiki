## Rooted tree

### Phylogenetic analysis
Phylogenetic trees obtained by ML, Bayes, NJ, or other methods can be used as input for CSUBST. Phylogenetic analysis software, such as [IQ-TREE](http://www.iqtree.org/), [RAxML-NG](https://github.com/amkozlov/raxml-ng), and [PhyloBayes](http://www.atgc-montpellier.fr/phylobayes/), usually returns an unrooted Newick tree so that subsequent tree rooting will be necessary.

### Tree rooting
Unrooted trees can be rooted by several methods including midpoint rooting (e.g., [phytools](https://www.phytools.org/)), the minimal ancestor deviation ([MAD](https://www.nature.com/articles/s41559-017-0193)), and phylogeny reconciliation (e.g, [Generax](https://github.com/BenoitMorel/GeneRax) and [NOTUNG](http://www.cs.cmu.edu/~durand/Lab/Notung/)). Reconciliation-based methods are recommended if a species tree is available.

## In-frame codon alignment

### Extracting coding sequences from transcripts

### Padding truncated sequences with Ns

### Generating protein alignments

### Generating codon alignments
With unaligned codon sequences and aligned protein sequences as input, this operation can be performed with [PAL2NAL](http://www.bork.embl.de/pal2nal/) or [`tranalign`](http://emboss.sourceforge.net/apps/cvs/emboss/apps/tranalign.html) in the EMBOSS tools.

### Trimming poorly aligned codon sites
CSUBST can save required RAM by excluding codons that do not align well.

### Further trimming non-analyzable sites