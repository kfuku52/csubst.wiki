# csubst benchmark

Use `csubst benchmark` to measure how a choice such as the
[expectation model](https://github.com/kfuku52/csubst/wiki/Choosing-an-expectation-model) affects a
convergence search. The command runs `csubst search` repeatedly on the
same alignment and rooted tree, recording runtime, output size and
summary statistics for each configuration.

The example below varies how CSUBST computes expected counts, weights
sites in the urn model and handles sparse counts. To examine one
setting in isolation, compare runs that agree on the other settings.

## Minimal command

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
New IQ-TREE fits use the same [default codon model](https://github.com/kfuku52/csubst/wiki/Choosing-a-codon-model)
as `search`, `ECMK07_GY0K+F+R4`. To reuse the fit supplied with either
[example dataset](https://github.com/kfuku52/csubst/wiki/csubst-dataset), pass `--iqtree_model ECMK07+F+R4`.

## Common benchmark dimensions

- `--benchmark_expectation_methods`
- `--benchmark_asrv_modes`
- `--benchmark_nonsyn_recode_modes`
- `--benchmark_sa_asr_modes`
- `--benchmark_pseudocount_modes`

## Scoring controls

- `--benchmark_score_column`
- `--benchmark_ocn_column`
- `--benchmark_min_score`
- `--benchmark_min_ocn`

The default score column is `omegaCany2spe`.

## Output files

By default, outputs are written under `csubst_benchmark/`, including:

- `csubst_benchmark_summary.tsv`
- `csubst_benchmark_summary.json`
- `csubst_outputs.tsv`
- per-run directories under `runs/`
- per-run logs and search outputs

The TSV summary is the easiest file to inspect in scripts or spreadsheets.
The JSON summary keeps the same run-level information in a structured format.

## Practical notes

- Run `csubst doctor` first when benchmarking a new dataset.
- Keep benchmark runs on the same machine and with similar thread settings if
  runtime comparisons matter.
- The benchmark command continues remaining configurations after a failed run
  by default. Use `--benchmark_keep_going no` to stop at the first failure.
- With either setting, a failed configuration makes the final exit status 2
  after the summary, per-run results, and failure logs have been written.
  All-success runs exit 0. Automation should check this exit status and retain
  the summary for diagnosis; continuing does not turn failures into success.

## Related pages

- [csubst benchmark-plot](https://github.com/kfuku52/csubst/wiki/csubst-benchmark-plot)
- [Benchmarking search settings](https://github.com/kfuku52/csubst/wiki/Benchmarking-search-settings)
- [Parallel processing and performance tuning](https://github.com/kfuku52/csubst/wiki/Parallel-processing-and-performance-tuning)
- [csubst search](https://github.com/kfuku52/csubst/wiki/csubst-search)
- [csubst doctor](https://github.com/kfuku52/csubst/wiki/csubst-doctor)
