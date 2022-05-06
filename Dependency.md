## CSUBST dependency
**CSUBST** runs on python 3 (tested with >=3.6.0). **CSUBST** installation with `pip install` will automatically install required packages except for the followings.
* [IQ-TREE](http://www.iqtree.org/) (**Required:** version 2.0.0 or later)
* [pyvolve](https://github.com/sjspielman/pyvolve) (Optional: required for `csubst simulate`)
* [matplotlib](https://matplotlib.org/3.1.1/index.html) (Optional: required for `csubst site`)
* [PyMOL](https://pymol.org/2/) (Optional: required for `csubst site --pdb`; Open-source version can be installed by [conda](https://anaconda.org/conda-forge/pymol-open-source) or [brew](https://github.com/brewsci/homebrew-bio))
* [mafft](https://mafft.cbrc.jp/alignment/software/)  (Optional: required for `csubst site --pdb`)
* [pypdb](https://github.com/williamgilpin/pypdb) (Optional: required for `csubst site --pdb besthit`)
* [biopython](https://biopython.org/) (Optional: required for `csubst site --pdb besthit`)
