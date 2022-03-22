## CSUBST installation
**CSUBST** can be installed by the following command. **IQ-TREE** should also be installed in the same environment; See [here](http://www.iqtree.org/doc/Quickstart#installation) for instruction. Try `conda install -c bioconda iqtree` if you are familiar with [conda](https://docs.conda.io/en/latest/).
```
# Installation with pip
pip install numpy cython # NumPy and Cython should be available upon csubst installation
pip install git+https://github.com/kfuku52/csubst
```

## Checking help message
```
# Installation if successful if this command shows help messages
csubst analyze -h 
```

## Test run
**CSUBST** contains out-of-the-box datasets. It may take a couple of minutes to complete the test run below, which will be successful if output files like `csubst_cb_2.tsv` are produced. See [CSUBST wiki](https://github.com/kfuku52/csubst/wiki) for detailed usage and interpretation of output files.

```
# Generate a test dataset
csubst dataset --name PGK

# Run csubst analyze
csubst analyze \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt
```