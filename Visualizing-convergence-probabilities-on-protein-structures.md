In the analysis of molecular convergence, there is a need to visualize which amino acid site the convergence is occurring at in the 3-dimensional protein structure.　To do that, **csubst** can output the convergent substitution probabilities in a file format that can be read directly by [UCSF Chimera](https://www.rbvi.ucsf.edu/chimera/).

First, `csubst analyze` should be run.
```
# Obtain an example dataset
csubst dataset --name PGK

# Run csubst analyze
csubst analyze \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--iqtree_model ECMK07+F+R4 \
--omega_method submodel \
--foreground foreground.txt \
--fg_stem_only yes \
--force_exhaustive yes \
--max_arity 2 \
--threads 4
```
The pair of branches 23 and 51 looks interesting as its ω<sub>C</sub> (omega_any2spe) is high. Let's visualize the convergent substitutions in this branch pair.
branch_id_1 | branch_id_2 | Sany2spe | Nany2spe | ENany2spe | ESany2spe | omega_any2spe
-- | -- | -- | -- | -- | -- | --
23 | 51 | 11.762 | 5.2726 | 1.4024 | 6.2267 | 1.9904

```
# Run csubst site
csubst site \
--threads 4 \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--branch_id 23,51 \
--ml_anc no \
--untrimmed_cds untrimmed_cds.fa
```
The above command will produce some files whose names start with `csubst_site.*`. `untrimmed_cds.fa` is necessary to align the numbering of amino acid sites between this untrimmed CDS and the trimmed alignment.

`csubst_site.pdf` shows site-wise convergent substitution probabilities with bar charts. All substitutions across the tree are shown in the tracks labeled `in the tree`, whereas the other tracks show specific categories of combinatorial substitutions in the target branch pair (branches 23 and 51).
![image](https://user-images.githubusercontent.com/19270515/108715133-ba4add00-751a-11eb-9581-d1c5bcd7ddbb.png)

To visualize the protein structure, a `pdb` file is needed, so let's create one for this protein using [SWISS-MODEL](https://swissmodel.expasy.org/). Start a new modeling project from [here](https://swissmodel.expasy.org/interactive), copy-and-paste the content of `csubst_site_Homo_sapiens_ENSG00000170950.fasta`, and then click the `Build Model` button. It may take a couple of minutes to complete the query. When the modeling is completed, download the project by clicking the `Save Project as Archive (Zip)` button.
![image](https://user-images.githubusercontent.com/19270515/108716874-ecf5d500-751c-11eb-9f46-9e7468bf1114.png)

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

