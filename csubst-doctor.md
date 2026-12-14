# csubst doctor

Before running a convergence search, check that the names in your
codon alignment match the tips of your rooted tree. `csubst doctor`
checks the [input files](https://github.com/kfuku52/csubst/wiki/Preparing-CSUBST-inputs), the foreground
labels and the IQ-TREE paths CSUBST will use.

The example assumes you have the files from
[`csubst dataset`](https://github.com/kfuku52/csubst/wiki/csubst-dataset) in the current directory.
Substitute your own paths when checking a new analysis.

## Minimal command

```bash
csubst doctor \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt
```

## What it checks

Typical checks include:

- the alignment file exists and can be read
- the rooted tree file exists and has matching tip labels
- foreground specifications can be parsed
- inferred IQ-TREE paths are sensible
- the IQ-TREE executable is callable, unless `--check_iqtree_exe no` is used
- 3Di backend settings, explicitly supplied local model directories, and
  state-cache path requirements when `--nonsyn_recode 3di20` is used

`doctor` does not load the 3Di models or verify their checkpoint contents.
For an offline model-readiness check, also run
`csubst download --resource esm3di-35m --no_download yes`, replacing the resource
with the backend you will use.

## Output files

By default, `csubst doctor` writes into `csubst_doctor/`:

- `csubst_doctor_summary.tsv`
- `csubst_doctor_summary.json`
- `csubst_outputs.tsv`
- `csubst.log`

The TSV is the quickest human-readable summary. The JSON keeps the same check
results in a structured format.

Report destinations are checked before the log is opened. A report must not
alias an input or the log, including through symbolic or hard links; such a
collision exits with status 2 without truncating either file. Manifest sizes
are finalized after the log closes, including when diagnostic checks fail.

## Failure policy

Use `--doctor_fail_level` to control when the command exits non-zero:

- `error`: fail on errors
- `warning`: fail on warnings or errors
- `never`: write diagnostics but do not fail

## Related pages

- [Preparing CSUBST inputs](https://github.com/kfuku52/csubst/wiki/Preparing-CSUBST-inputs)
- [Foreground specification](https://github.com/kfuku52/csubst/wiki/Foreground-specification)
- [Dependency](https://github.com/kfuku52/csubst/wiki/Dependency)
- [csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search)
