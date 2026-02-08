There may be a need to visualize the specific amino acid sites where convergence is occurring within a 3D protein structure. For such analyses, CSUBST can generate outputs directly readable by [PyMOL](https://pymol.org/2/) or [UCSF Chimera](https://www.rbvi.ucsf.edu/chimera/).

For general interpretation of `csubst site` outputs (e.g., `csubst_site.pdf`, `csubst_site.tsv`, `csubst_site.state.pdf`, `csubst_site.tree_site.*`), see:
[Interpreting output files of `csubst site`](https://github.com/kfuku52/csubst/wiki/Interpreting-output-files-of-csubst-site)

## Preparation

First, run `csubst analyze` to identify convergent branch combinations.

```bash
# Obtain an example dataset
csubst dataset --name PGK

# Run csubst analyze
csubst analyze \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt
```

Then choose branch combinations of interest from `csubst_cb_*.tsv` (for example, `23,51`).

## Visualization with PyMOL

Run `csubst site` with `--pdb`:

```bash
csubst site \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--branch_id 23,51 \
--pdb besthit
```

This creates `csubst_site.branch_id23,51/` and structure-linked files. With `--pdb besthit`, CSUBST searches structural databases automatically (RCSB PDB first; then UniProt/AlphaFold routes if needed). You can also pass a local PDB path directly to `--pdb`.

The file `csubst_site.<PDB_ID>.pymol.pse` is a prepared PyMOL session with convergence/divergence mapped to the structure. Typical color semantics are:

- Red: convergent sites above `--pymol_min_combinat_prob`
- Blue: divergent sites above `--pymol_min_combinat_prob`
- Dark gray: sites with non-combinatorial substitutions above `--pymol_min_single_prob`
- Light gray: remaining sites

<img width="645" alt="image" src="https://user-images.githubusercontent.com/19270515/159486751-c15977f9-6031-4c16-a307-399af6cfbfc9.png">

It is also important to inspect `csubst_site.<PDB_ID>.fa` and verify that the query-structure alignment is sensible before interpreting mapped sites.

## Visualization with UCSF Chimera

### Generate Chimera input

```bash
csubst site \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--branch_id 23,51 \
--untrimmed_cds untrimmed_cds.fa
```

`--untrimmed_cds` is required to align residue numbering between trimmed alignment coordinates and full-length protein coordinates.

### Homology modeling (if needed)

If no suitable experimental structure is available, build a model (for example via [SWISS-MODEL](https://swissmodel.expasy.org/)) and export a PDB file.

![image](https://user-images.githubusercontent.com/19270515/108716874-ecf5d500-751c-11eb-9f46-9e7468bf1114.png)

### UCSF Chimera workflow

After opening `model.pdb` in Chimera, load the CSUBST attribute file (e.g., `csubst_site_<query>.chimera.txt`) through **Tools -> Structure Analysis -> Define Attribute**, then render by attribute (e.g., `condivPP`) with an appropriate palette.

![image](https://user-images.githubusercontent.com/19270515/108718591-e7998a00-751e-11eb-8132-7ca85db7d3f4.png)

![image](https://user-images.githubusercontent.com/19270515/108719802-50cdcd00-7520-11eb-8eae-44243e4e0aa9.png)
