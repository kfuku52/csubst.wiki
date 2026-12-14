# Parallel processing and performance tuning

Start with a representative alignment and record the runtime and peak
memory of one `csubst search` run. To see whether additional workers
help, repeat the same analysis with a different `--threads` value.
Keep the set of branches, statistics and output tables fixed so the
runs perform comparable work.

CSUBST can distribute work across processes. Each process can also
use multiple threads for numerical operations. These two settings
share the same CPU resources.

## Current performance controls

The main controls are:

- `--threads`: number of CSUBST worker processes (default: `1`)
- `--blas_threads`: native BLAS/OpenMP threads per process (default: `1`)
- `--output_stat`: convergence/divergence statistic groups to calculate and keep
- `--max_arity` and `--max_combination`: higher-order search-space limits
- `--branch_dist`: whether to calculate inter-branch distances
- `--b`, `--s`, `--bs`, `--cs`, and `--cbs`: optional output tables

CSUBST now chooses process partitioning and dense/sparse internal representations
automatically. Older options such as `--parallel_backend`,
`--parallel_chunk_factor`, `--sub_tensor_backend`, and
`--parallel_min_items_*` have been removed and should not be used in new
commands.

Keep `--blas_threads 1` when using multiple `--threads`. Increasing both can
oversubscribe the CPUs and make a run slower or more memory intensive.

`--output_stat` materially changes workload size. The default is
`any2any,any2dif,any2spe`; keep it fixed when comparing performance.

## Practical benchmarking workflow

### 1. Establish a single-thread baseline

```bash
csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --threads 1 \
  --blas_threads 1 \
  --output_stat any2any,any2dif,any2spe \
  --branch_dist no \
  --calibrate_longtail no
```

### 2. Sweep worker counts

Compare separate runs with `--threads 1`, `--threads 2`, `--threads 4`, and
`--threads 8`, keeping the scientific settings fixed. `--threads` takes a
single integer, not a comma-separated list. For example:

```bash
for threads in 1 2 4 8; do
  csubst search \
    --alignment_file alignment.fa.gz \
    --rooted_tree_file tree.nwk \
    --foreground foreground.txt \
    --threads "$threads" \
    --blas_threads 1 \
    --output_stat any2any,any2dif,any2spe \
    --branch_dist no \
    --calibrate_longtail no \
    --outdir "threads_$threads"
done
```

Distinct output directories preserve all four results. More workers are not
always faster: small datasets can be dominated by process-startup and data
transfer overhead, while large jobs can become limited by memory bandwidth or
RAM.

### 3. Measure runtime and peak RAM together

On macOS:

```bash
/usr/bin/time -l -p csubst search \
  --alignment_file alignment.fa.gz \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --threads 4 \
  --blas_threads 1 \
  --output_stat any2any,any2dif,any2spe \
  --branch_dist no \
  --calibrate_longtail no
```

Track:

- `real` for wall-clock runtime
- `maximum resident set size` for peak RAM

On Linux, `/usr/bin/time -v` reports the same kinds of measurements.

### 4. If runtime or memory use is too high

Try the following, while keeping biologically relevant settings unchanged:

1. benchmark fewer `--threads`; each worker has overhead
2. request only the statistic groups needed with `--output_stat`
3. disable `--branch_dist` if inter-branch distances are not required
4. avoid large optional site-axis tables unless needed
5. constrain higher-order searches with `--max_arity`, `--max_combination`, and
   an appropriate `--cutoff_stat`

Use `csubst benchmark` when you want repeatable comparisons over a parameter
grid. See [Benchmarking search settings](https://github.com/kfuku52/csubst/wiki/Benchmarking-search-settings).

## Accuracy checks after changing performance settings

Compare outputs from one thread and multiple threads, especially:

- `omegaC*`
- core `OC*`, `EC*`, `dNC*`, and `dSC*` columns
- branch-level substitution counters (`S_sub_*`, `N_sub_*`)

Results should match exactly or differ only by tiny floating-point noise from a
different reduction order. Performance settings should not materially change
the biological result.

## Minimal benchmark table

| threads | blas_threads | output_stat | real sec | peak RAM bytes |
|---:|---:|---|---:|---:|
| 1 | 1 | `any2any,any2dif,any2spe` | ... | ... |
| 2 | 1 | `any2any,any2dif,any2spe` | ... | ... |
| 4 | 1 | `any2any,any2dif,any2spe` | ... | ... |
| 8 | 1 | `any2any,any2dif,any2spe` | ... | ... |

Record the CSUBST version, operating system, CPU, and input dataset with the
table so later comparisons remain interpretable.
