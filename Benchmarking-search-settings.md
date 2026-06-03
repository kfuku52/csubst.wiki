# Benchmarking search settings

`csubst benchmark` runs `csubst search` repeatedly on the same input while
varying selected search settings. This is useful when you want to compare
runtime, output size, and convergence-score behavior across parameter choices
without manually launching each run.

## Benchmark multiple search settings on the same input

The example below compares expectation methods, among-site rate variation
handling, and pseudocount modes:

```bash
csubst benchmark \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --benchmark_expectation_methods codon_model,urn \
  --benchmark_asrv_modes each,file \
  --benchmark_pseudocount_modes none,empirical
```

Each comma-delimited `--benchmark_*` option defines one dimension of the
benchmark grid. For every combination, CSUBST launches a corresponding
`csubst search` run and records summary metrics.

This writes the benchmark outputs under `csubst_benchmark/`, including:

- `csubst_benchmark_summary.tsv`
- `csubst_benchmark_summary.json`
- `csubst_outputs.tsv`
- per-run logs and output files

The TSV summary is the easiest file to inspect in scripts or spreadsheets.
The JSON summary keeps the same run-level information in a structured format.
The output manifest helps downstream tools find the generated benchmark files.

## Plot and compare existing benchmark outputs

After one or more benchmark runs are complete, use `csubst benchmark-plot` to
collect their summaries and generate an overview figure:

```bash
csubst benchmark-plot \
  --benchmark_dir . \
  --benchmark_plot_format pdf
```

By default, `--benchmark_dir` is scanned recursively for benchmark summaries.
This makes it possible to compare multiple `csubst_benchmark/` directories
created under different project folders.

This writes the plot-comparison outputs under `csubst_benchmark_plot/`,
including:

- `csubst_benchmark_plot_runs.tsv`
- `csubst_benchmark_plot_summary.tsv`
- `csubst_benchmark_plot_summary.json`
- `csubst_benchmark_plot_overview.pdf`
- `csubst_outputs.tsv`

Use `--benchmark_plot_format png` or `--benchmark_plot_format svg` if you want
a different overview-figure format.

## Practical notes

- Run `csubst doctor` first when benchmarking a new dataset, so input-path or
  IQ-TREE issues do not get repeated across many benchmark runs.
- Keep benchmark runs on the same machine and with similar thread settings if
  you want runtime comparisons to be meaningful.
- The benchmark command continues remaining configurations after a failed run
  by default. Use `--benchmark_keep_going no` when you want the first failure
  to stop the benchmark.
- If you only need to compare existing benchmark summaries, run
  `csubst benchmark-plot`; it does not rerun `csubst search`.
