## Rooted tree

### Phylogenetic analysis
Phylogenetic trees obtained by ML, Bayes, NJ, or other methods can be used as input for CSUBST. Phylogenetic analysis software, such as [IQ-TREE](http://www.iqtree.org/), [RAxML-NG](https://github.com/amkozlov/raxml-ng), and [PhyloBayes](http://www.atgc-montpellier.fr/phylobayes/), usually returns an unrooted Newick tree so that subsequent tree rooting will be necessary.

### Tree rooting
Unrooted trees can be rooted by several methods including midpoint rooting (e.g., [FigTree](https://github.com/rambaut/figtree) and [phytools](https://www.phytools.org/)), the minimal ancestor deviation ([MAD](https://www.nature.com/articles/s41559-017-0193)), [outgroup rooting](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7149615/#:~:text=Outgroup%20Rooting,-There%20are%20several&text=Outgroup%20method%20assumes%20that%20one,2011%2C%20Williams%2C%202014), and phylogeny reconciliation (e.g, [Generax](https://github.com/BenoitMorel/GeneRax) and [NOTUNG](http://www.cs.cmu.edu/~durand/Lab/Notung/)). Reconciliation-based methods are recommended if a species tree is available.

## In-frame codon alignment

### Extracting coding sequences from transcripts
Transcripts (i.e., mRNA) contain both protein-coding sequences (CDSs) and untranslated regions (UTRs), and the former should be extracted for CSUBST. The code below shows an example of how [Transdecoder](https://github.com/TransDecoder/TransDecoder/wiki), [SeqKit](https://bioinf.shenwei.me/seqkit/), and [CDSKIT](https://github.com/kfuku52/cdskit) can be combined to extract the longest CDSs from a transcriptome assembly by [Trinity](https://github.com/trinityrnaseq/trinityrnaseq/wiki) containing isoforms. Note that `cdskit aggregate -x "-i"` collapses isoforms by sequence names.
```
TransDecoder.LongOrfs -G universal -m 50 -t "Trinity.fasta"

seqkit rmdup --by-seq "Trinity.fasta.transdecoder_dir/longest_orfs.cds" \
| cdskit pad \
| seqkit sort --by-name \
| cdskit aggregate -x "-i" \
> "longest_cds.fa"
```
### Padding truncated sequences with Ns
The complete CDSs, which start with a start codon and end with a stop codon, are ideal, but truncated CDSs are still analyzable. 
```
cdskit pad --codontable 1 --seqfile "longest_cds.fa" \
| cdskit mask --codontable 1 --outfile "longest_cds.inframe.fa"
```
### Generating codon alignments
With unaligned codon sequences and aligned protein sequences as input, this operation can be performed with [PAL2NAL](http://www.bork.embl.de/pal2nal/) or [`tranalign`](http://emboss.sourceforge.net/apps/cvs/emboss/apps/tranalign.html) in the EMBOSS tools.

```
transeq \
-sequence tmp.cds.fasta \
-outseq tmp.pep.fasta \
-frame 1 \
-table 0

mafft \
--auto \
--amino \
--thread ${NSLOTS} \
--quiet \
tmp.pep.fasta \
> tmp.pep.aln.fasta

tranalign \
-table ${emboss_table} \
-asequence tmp.cds.fasta \
-bsequence tmp.pep.aln.fasta \
-outseq ${og_id}.cds.aln.fasta
```

### Trimming poorly aligned codon sites
CSUBST can save required RAM by excluding codons that do not align well.

```
trimal \
-in untrimmed.pep.fasta \
-backtrans untrimmed.cds.degap.fasta \
-out ${og_id}.cds.trimal.tmp1.fasta \
-ignorestopcodon \
-automated1
```

```
clipkit \
untrimmed.pep.fasta \
--input_file_format 'fasta' \
--output_file_format 'fasta' \
--output ${og_id}.pep.clipkit.fasta \
--log

cdskit backtrim \
--codontable ${genetic_code} \
--seqfile ${file_og_untrimmed_aln_analysis} \
--trimmed_aa_aln ${og_id}.pep.clipkit.fasta \
| cdskit rmseq \
--problematic_percent 100 \
--outfile ${og_id}.cds.clipkit.fasta
```

### Further trimming non-analyzable sites

```
cdskit hammer \
--seqfile ${file_og_trimmed_aln_analysis} \
--outfile 'mapdnds_input.fasta' \
--codontable ${genetic_code} \
--nail 4
```