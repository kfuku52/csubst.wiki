# csubst benchmark-plot

After running [`csubst benchmark`](https://github.com/kfuku52/csubst/wiki/csubst-benchmark), use
`csubst benchmark-plot` to compare results across settings. It reads
saved summaries and produces a figure and tables, so you can explore
different metrics without repeating the searches.

Run the example from a directory containing one or more benchmark
output folders. The dot in `--benchmark_dir .` selects that directory.

## Minimal command

```bash
csubst benchmark-plot \
  --benchmark_dir . \
  --benchmark_plot_format pdf
```

By default, `--benchmark_dir` is scanned recursively for benchmark summaries.
This makes it possible to compare multiple `csubst_benchmark/` directories
created under different project folders.

## Common options

- `--benchmark_dir`: root directory to scan for benchmark outputs
- `--benchmark_plot_recursive yes|no`: whether to scan recursively
- `--benchmark_plot_metrics`: numeric summary columns to compare
- `--benchmark_plot_format pdf|png|svg`: overview-figure format

## Output files

By default, outputs are written under `csubst_benchmark_plot/`, including:

- `csubst_benchmark_plot_runs.tsv`
- `csubst_benchmark_plot_summary.tsv`
- `csubst_benchmark_plot_summary.json`
- `csubst_benchmark_plot_overview.pdf`
- `csubst_outputs.tsv`

Use `--benchmark_plot_format png` or `--benchmark_plot_format svg` if you want
a different overview-figure format.

## Related pages

- [csubst benchmark](https://github.com/kfuku52/csubst/wiki/csubst-benchmark)
- [Benchmarking search settings](https://github.com/kfuku52/csubst/wiki/Benchmarking-search-settings)
- [Parallel processing and performance tuning](https://github.com/kfuku52/csubst/wiki/Parallel-processing-and-performance-tuning)
