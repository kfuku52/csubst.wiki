There may be a need to visualize the specific amino acid site where convergence is occurring within the 3-dimensional protein structure. For such analyses, CSUBST can generate convergent substitution probabilities in a file format that is directly readable by [PyMOL](https://pymol.org/2/) or [UCSF Chimera](https://www.rbvi.ucsf.edu/chimera/).

## Preparation

First, `csubst analyze` should be run to identify convergent branch combinations.
```
# Obtain an example dataset
csubst dataset --name PGK

# Run csubst analyze
csubst analyze \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt
```
The pair of branches 23 and 51 appears interesting, as its ω<sub>C</sub><sup>any→spe</sup> (omegaCany2spe) value is relatively high. Let's proceed to visualize the convergent substitutions within this branch pair.
| branch_id_1 | branch_id_2 | dist_bl | dist_node_num | branch_num_fg | branch_num_mg | is_fg | is_mf | is_mg | omegaCany2any | omegaCany2dif | omegaCany2spe | omegaCdif2any | omegaCdif2dif | omegaCdif2spe | omegaCspe2any | omegaCspe2dif | omegaCspe2spe | dNCany2any | dNCany2dif | dNCany2spe | dNCdif2any | dNCdif2dif | dNCdif2spe | dNCspe2any | dNCspe2dif | dNCspe2spe | dSCany2any | dSCany2dif | dSCany2spe | dSCdif2any | dSCdif2dif | dSCdif2spe | dSCspe2any | dSCspe2dif | dSCspe2spe | OCNCoD | OCSCoD | OCN_linreg_residual | OCS_linreg_residual | N_sub_1 | N_sub_2 | S_sub_1 | S_sub_2 | OCNany2any | OCNany2dif | OCNany2spe | OCNdif2any | OCNdif2dif | OCNdif2spe | OCNspe2any | OCNspe2dif | OCNspe2spe | OCSany2any | OCSany2dif | OCSany2spe | OCSdif2any | OCSdif2dif | OCSdif2spe | OCSspe2any | OCSspe2dif | OCSspe2spe | ECNany2any | ECNany2dif | ECNany2spe | ECNdif2any | ECNdif2dif | ECNdif2spe | ECNspe2any | ECNspe2dif | ECNspe2spe | ECSany2any | ECSany2dif | ECSany2spe | ECSdif2any | ECSdif2dif | ECSdif2spe | ECSspe2any | ECSspe2dif | ECSspe2spe | omegaCany2any_nocalib | omegaCany2dif_nocalib | omegaCany2spe_nocalib | omegaCdif2any_nocalib | omegaCdif2dif_nocalib | omegaCdif2spe_nocalib | omegaCspe2any_nocalib | omegaCspe2dif_nocalib | omegaCspe2spe_nocalib | dSCany2any_nocalib | dSCany2dif_nocalib | dSCany2spe_nocalib | dSCdif2any_nocalib | dSCdif2dif_nocalib | dSCdif2spe_nocalib | dSCspe2any_nocalib | dSCspe2dif_nocalib | dSCspe2spe_nocalib |
|-------------|-------------|---------|---------------|---------------|---------------|-------|-------|-------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|--------|--------|---------------------|---------------------|---------|---------|---------|---------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|
| 23          | 51          | 0.6835  | 3             | 2             | 0             | Y     | N     | N     | 1.1187        | 1.1599        | 1.9904        | 0.6689        | 0.655         | 1.1572        | 1.0845        | 1.3671        | 2.045         | 1.3694     | 0.9529     | 3.7597     | 0.6443     | 0.5622     | 2.2102     | 1.5255     | 1.0492     | 3.8577     | 1.224      | 0.8215     | 1.8889     | 0.9632     | 0.8583     | 1.91       | 1.4066     | 0.7674     | 1.8864     | 0.6875 | 1.3919 | 2.1258              | 5.184               | 51.4533 | 26.144  | 94.5347 | 65.7046 | 12.9421    | 7.6695     | 5.2726     | 1.0789     | 0.8945     | 0.1844     | 11.8632    | 6.775      | 5.0882     | 20.2121    | 8.4501     | 11.762     | 6.55       | 5.254      | 1.296      | 13.6621    | 3.196      | 10.4661    | 9.451      | 8.0486     | 1.4024     | 1.6745     | 1.591      | 0.0835     | 7.7766     | 6.4576     | 1.319      | 16.5127    | 10.2859    | 6.2268     | 6.7999     | 6.1214     | 0.6785     | 9.7128     | 4.1645     | 5.5483     | 1.1187                | 1.1599                | 1.9904                | 0.6689                | 0.655                 | 1.1572                | 1.0845                | 1.3671                | 2.045                 | 1.224              | 0.8215             | 1.8889             | 0.9632             | 0.8583             | 1.91               | 1.4066             | 0.7674             | 1.8864             |

## Visualization with PyMOL

### `csubst site`
Before executing this command, please ensure that all necessary packages for csubst site are installed. You can find the list of required packages [here](https://github.com/kfuku52/csubst/wiki/Dependency).
```
# Run csubst site
csubst site \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--branch_id 23,51 \
--pdb besthit
```
The command above will generate several files in the newly created subdirectory csubst_site.branch_id23,51. By using the `--pdb besthit` option, CSUBST will automatically search the RCSB PDB database for a protein with a similar, experimentally determined structure. If no match is found, CSUBST will perform an NCBI's QBLAST search against the UNIPROT database to obtain a pdb file from the AlphaFold Protein Structure Database. As of March 22, 2022, the best match was the structure of human phosphoglycerate kinase (2X15). Alternatively, you can provide a PATH to a pdb file using the `--pdb` option if you prefer to select or prepare the file yourself, for instance, by homology modeling (see below).

The `csubst_site.2X15.pdf` file presents site-wise convergence/divergence probabilities as bar charts. The tracks labeled “Branch-wise substitutions in the entire tree” show the total substitutions across all branches, while “Branch-wise substitutions in the targets” focuses on branches 23 and 51. Black and gray bars represent nonsynonymous and synonymous substitutions, respectively.

The “Posterior prob. of any2spe/any2dif” section displays site-wise posterior probabilities for convergence/divergence in the foreground branches. Red/blue bars indicate nonsynonymous combinatorial substitutions, and gray bars indicate synonymous substitutions. The x-axis corresponds to codon positions in the alignment: for instance, codon site 1 covers nucleotides 1–3, codon site 2 covers nucleotides 4–6, and so on (assuming no initial gaps). If gaps are included, the percentage gap (% gap) appears as a gray-scale bar (barely visible near X=50 in the top panel).

Combinatorial substitutions are labeled, for example, “S203N,” which signifies that at site 203 of the protein [2X15](https://www.rcsb.org/structure/2x15), Serine (S) in the ancestral nodes of both branches 23 and 51 was substituted by Asparagine (N) in both descendant nodes (convergence). A label like “K133I/Q” indicates that ancestral Lysine (K) changed to Isoleucine (I) on branch 23 and Glutamine (Q) on branch 51. Occasionally, you may see a label such as “A0P”, with zero indicating that the site where substitutions were detected in the alignment has no corresponding position in the protein structure.

<img width="589" alt="image" src="https://user-images.githubusercontent.com/19270515/159485099-9c60a6d3-4346-4c1b-b8ff-73d2b9b59ac4.png">

The file `csubst_site.2X15.pymol.pse` is a PyMOL session where convergent and divergent amino acid substitutions are already mapped. Please note that the side chains are those found in the protein from the databases, so amino acid substitutions in the convergent lineages may result in different structures and arrangements. The color coding is as follows:

- Red: Convergent sites with a joint substitution probability greater than the value set for `--pymol_min_combinat_prob`.
- Blue: Divergent sites with a joint substitution probability greater than the value set for `--pymol_min_combinat_prob`.
- Dark gray: Sites with substitutions not present in all foreground branches, with a probability greater than the value set for `--pymol_min_single_prob`.
- Light gray: All other sites.

<img width="645" alt="image" src="https://user-images.githubusercontent.com/19270515/159486751-c15977f9-6031-4c16-a307-399af6cfbfc9.png">

Site-wise substitution probabilities and other statistics can be found in the csubst_site.2X15.tsv file. Although this table provides site-wise values of O<sub>C</sub><sup>N</sup> and O<sub>C</sub><sup>S</sup>, these values correspond to, and are more accurately referred to as, P<sub>l</sub>(S<sub>C</sub>|D,θ) in [Fukushima & Pollock (2023)](https://www.nature.com/articles/s41559-022-01932-7).

### UniProt feature annotations (csubst site)
When `--pdb` is used, csubst can append UniProt feature annotations to the `csubst_site.*.tsv` table. By default, all feature types are considered, but site-invariant/redundant annotations (e.g., full-length "Chain" features and constant columns such as `uniprot_acc_*`) are excluded. The default columns are:

- `uniprot_feature_count_<seq>`
- `uniprot_feature_descriptions_<seq>`

The description string starts with the feature type (e.g., `Topological domain: ...`), so `uniprot_feature_types_*` is omitted by default. To filter feature types, use `--uniprot_feature_types "Active site,Binding site"`. To keep all redundant columns, set `--uniprot_include_redundant yes` (this restores `uniprot_acc_*` and `uniprot_feature_types_*`).

| codon_site_alignment | nuc_site_alignment | OCSany2any | OCSspe2any | OCSany2spe | OCSspe2spe | OCSany2dif | OCNany2any | OCNspe2any | OCNany2spe | OCNspe2spe | OCNany2dif | gap_rate_all | gap_rate_target | S_sub  | N_sub  | S_sub_23 | S_sub_51 | N_sub_23 | N_sub_51 | cdn_23 | cdn_51 | cdn_23_anc | cdn_51_anc | aa_23 | aa_51 | aa_23_anc | aa_51_anc | aa_23_hydrophobicity | aa_51_hydrophobicity | aa_23_anc_hydrophobicity | aa_51_anc_hydrophobicity | aa_2X15_A | codon_site_2X15_A | codon_site_pdb_2X15_A |
|----------------------|--------------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|--------------|-----------------|--------|--------|----------|----------|----------|----------|--------|--------|------------|------------|-------|-------|-----------|-----------|----------------------|----------------------|--------------------------|--------------------------|-----------|-------------------|-----------------------|
| 1                    | 1                  | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0            | 0               | 0.0001 | 1.0018 | 0.0001   | 0        | 0.9984   | 0        | ATA    | ATG    | ATG        | ATG        | I     | M     | M         | M         | 197                  | 224                  | 224                      | 224                      |           | 0                 | 0                     |
| 2                    | 4                  | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0            | 0               | 6.468  | 2.013  | 0.0003   | 0.1364   | 0.9955   | 0        | ACT    | TCT    | TCT        | TCT        | T     | S     | S         | S         | 172                  | 155                  | 155                      | 155                      | S         | 1                 | 2                     |
| 3                    | 7                  | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0            | 0               | 6.279  | 0.0009 | 0.0012   | 0.0003   | 0        | 0        | CTT    | CTT    | CTT        | CTT        | L     | L     | L         | L         | 201                  | 201                  | 201                      | 201                      | L         | 2                 | 3                     |
| 4                    | 10                 | 0.0008     | 0          | 0          | 0          | 0.0008     | 0          | 0          | 0          | 0          | 0          | 0            | 0               | 4.6049 | 0.0001 | 0.0135   | 0.0596   | 0        | 0        | TCC    | TCT    | TCC        | TCT        | S     | S     | S         | S         | 155                  | 155                  | 155                      | 155                      | S         | 3                 | 4                     |
| 5                    | 13                 | 0          | 0          | 0          | 0          | 0          | 0.9978     | 0.9972     | 0.0001     | 0.0001     | 0.9977     | 0            | 0               | 5.1581 | 5.0176 | 0.0001   | 0.0001   | 0.9997   | 0.9981   | AGA    | AAG    | AAC        | AAC        | R     | K     | N         | N         | 274                  | 236                  | 195                      | 195                      | N         | 4                 | 5                     |

The file `csubst_site.state.pdf` characterizes substitution patterns in all branches (black) and foreground branches (red or blue). The upper panels display the total number (or probability) of all substitution patterns, categorized by ancestral and derived states. There are 380 and 174 patterns for nonsynonymous and synonymous substitutions, respectively, in the standard genetic code. The middle panel shows the counts of the substitution patterns and their 'site specificity index', which is measured using Yanai's tau [(Yanai et al., 2005)](https://doi.org/10.1093/bioinformatics/bti042). If a specific substitution pattern occurs exclusively at a particular codon site throughout the phylogenetic tree, its site specificity index will be 1.0. If the substitution pattern occurs at many codon sites, the value will approach 0.0. The lower panels display the distribution of inter-branch distances among substitution patterns.

<img width="579" alt="image" src="https://github.com/kfuku52/csubst/assets/19270515/d4cc265d-c5ed-4157-b99c-bd5037bb1506">

Raw data for `csubst_site.state.pdf` are stored in `csubst_site.state_N.tsv` and `csubst_site.state_S.tsv`. `site_tsi` represents the site specificity index.

| group | state_from | state_to | all     | target | target_combinat | has_target_high_combinat_prob_site | site_tsi | site_rank1 | site_rank2 | site_rank3 | site_rank4 | site_rank5 | max_dist_bl |
| ----- | ---------- | -------- | ------- | ------ | --------------- | ---------------------------------- | -------- | ---------- | ---------- | ---------- | ---------- | ---------- | ----------- |
| nsy   | A          | C        | 1.1885  | 1.1562 | 0               | FALSE                              | 0.8411   | 0.9997     | 0.1846     | 0.0009     | 0.0006     | 0.0005     |             |
| nsy   | A          | D        | 5.0092  | 1.993  | 0               | FALSE                              | 0.3985   | 1.996      | 1.005      | 0.9876     | 0.6996     | 0.3036     | 1.27025552  |
| nsy   | A          | E        | 10.2446 | 2.0692 | 0.0003          | FALSE                              | 0.3019   | 3.0933     | 1.9059     | 1.0278     | 0.999      | 0.9772     | 1.35784117  |

| group | state_from | state_to | all     | target | target_combinat | has_target_high_combinat_prob_site | site_tsi | site_rank1 | site_rank2 | site_rank3 | site_rank4 | site_rank5 | max_dist_bl |
| ----- | ---------- | -------- | ------- | ------ | --------------- | ---------------------------------- | -------- | ---------- | ---------- | ---------- | ---------- | ---------- | ----------- |
| A     | GCA        | GCC      | 17.0478 | 0.4949 | 0.0002          | FALSE                              | 0.1183   | 2.0176     | 1.8837     | 1.8671     | 1.1525     | 1.0689     | 1.4513962   |
| A     | GCA        | GCG      | 10.6572 | 0.0104 | 0               | FALSE                              | 0.2796   | 2.9801     | 2.5292     | 1.22       | 0.9906     | 0.9343     | 1.51583773  |
| A     | GCA        | GCT      | 40.5328 | 3.9995 | 0.3503          | FALSE                              | 0.1278   | 5.1793     | 4.4719     | 3.9342     | 3.4941     | 3.2934     | 1.72422704  |

It's also important to check the csubst_site.2X15.fa file to ensure that the protein `2X15` aligns well with the input sequences. In this particular case, the alignment appears to be without issues. However, manual inspection is crucial as sometimes a protein with little similarity to the query is used as a template.

<img width="1314" alt="image" src="https://user-images.githubusercontent.com/19270515/159487846-bee5289f-ae0d-41f0-af7b-fbc3b75b5d20.png">

## Visualization with UCSF Chimera

### CSUBST
```
# Run csubst site
csubst site \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--branch_id 23,51 \
--untrimmed_cds untrimmed_cds.fa
```
The above command will produce some files in the newly created subdirectory `csubst_site.branch_id23,51`. `--untrimmed_cds` is necessary to align the numbering of amino acid sites between the input alignment and a complete protein sequence without trimming (which should be identical to the sequence for homology modeling).

### Homology modeling

To visualize the protein structure, a `pdb` file is needed, so let's create one for this protein using [SWISS-MODEL](https://swissmodel.expasy.org/). Start a new modeling project from [here](https://swissmodel.expasy.org/interactive), copy-and-paste the content of `csubst_site_Homo_sapiens_ENSG00000170950.fasta`, and then click the `Build Model` button. It may take a couple of minutes to complete the query. When the modeling is completed, download the project by clicking the `Save Project as Archive (Zip)` button.
![image](https://user-images.githubusercontent.com/19270515/108716874-ecf5d500-751c-11eb-9f46-9e7468bf1114.png)

### UCSF Chimera

After unzipping the downloaded file, you can find a `pdb` file in `Untitled_Project_YYYY-MM-DD/model/01/model.pdb`. Let's feed this file into **UCSF Chimera**.

- **UCSF Chimera window:** File -> Open -> File name: `model.pdb`
- **UCSF Chimera window:** Presets -> Interactive 3 (hydrophobicity surface)
- **UCSF Chimera window:** Favorites -> Command Line
- **UCSF Chimera window:** Command: `set bg_color white` (hit Enter to apply)
- **UCSF Chimera window:** Command: `color grey` (hit Enter to apply)
- **UCSF Chimera window:** Command: `set silhouette` (hit Enter to apply)
- **UCSF Chimera window:** Tools -> Structure Analysis -> Define Attribute
- **Define Attribute window:** File name: `csubst_site_Homo_sapiens_ENSG00000170950.chimera.txt` -> Open
- (**Chimera Error window:** You can safely `Close`  the errors complaining something like `Selector (:1) on data line 1 matched nothing`.)
- **Render/Select by Attribute window:** Attributes of: `residues`
- **Render/Select by Attribute window:** Attribute: `condivPP`
- **Render/Select by Attribute window:** Palette: `Cyan-Maroon`
- **Render/Select by Attribute window:** Adjust the colors. See below.
- **Render/Select by Attribute window:** Click `Apply` and `OK`

![image](https://user-images.githubusercontent.com/19270515/108718591-e7998a00-751e-11eb-8132-7ca85db7d3f4.png)

Your substitutions go structural. Enjoy!

![image](https://user-images.githubusercontent.com/19270515/108719802-50cdcd00-7520-11eb-8eae-44243e4e0aa9.png)

## Visualizing higher-order convergence
Convergence/Divergence in more than two branches can be visualized by simply increasing the number of branches passed to `--branch_id` (e.g., `23,37,51`).
