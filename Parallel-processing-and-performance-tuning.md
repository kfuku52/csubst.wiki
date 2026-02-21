# Parallel processing and performance tuning

This page explains how parallel processing works in CSUBST, how to tune it, and how to validate runtime and memory behavior.

## Visual tuning workflow

![Parallel tuning workflow](parallel-tuning-workflow.svg)

This flow summarizes the recommended benchmark order: baseline, thread sweep, runtime/RAM collection, tuning, and parity checks.

## Scope

The options below mainly affect `csubst analyze`, especially combinatorial reducer workloads (`cb`, `cbs`) and expected-stat table generation.

## Relevant CLI options

- `--threads INTEGER`
- `--parallel_backend auto|multiprocessing|threading|loky`
- `--parallel_chunk_factor INT`
- `--parallel_chunk_factor_reducer INT`
- `--sub_tensor_backend auto|dense|sparse`
- `--output_stat STAT1,STAT2,...`

Current defaults:

- `--parallel_backend auto` resolves to `multiprocessing`.
- `--parallel_chunk_factor 1`
- `--parallel_chunk_factor_reducer 4`
- effective worker count is capped by workload size (CSUBST does not spawn more workers than useful tasks).
- `--output_stat any2any,any2dif,any2spe`

`--output_stat` directly changes workload size. Requesting fewer combinatorial statistics can reduce runtime and memory use.

## How scheduling works

### 1) Worker capping

If there are fewer tasks than requested threads, CSUBST reduces `n_jobs` to match task count.  
This avoids process startup overhead and empty workers.

### 2) Chunk splitting

Work can be split into multiple chunks per worker:

- general tasks use `--parallel_chunk_factor`
- reducer tasks use `--parallel_chunk_factor_reducer`

Larger chunk factors can improve load balancing for heterogeneous workloads, but too large values can add overhead.

### 3) Backend policy

`--parallel_backend` controls parallel runtime backend selection:

- `auto`: `multiprocessing` (recommended default)
- `multiprocessing`: explicit process-based parallelism
- `threading`: explicit thread-based parallelism
- `loky`: explicit loky backend

For most large CSUBST reducer workloads, `multiprocessing` gives more stable scaling.

## Practical tuning workflow

### Step 1: establish a baseline

Run with one thread and fixed analysis flags:

```bash
csubst analyze \
  --alignment_file alignment.fa \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --threads 1 \
  --output_stat any2any,any2dif,any2spe \
  --branch_dist no \
  --calibrate_longtail no
```

### Step 2: sweep thread counts

Compare `--threads 1,2,4,8` with the same inputs and flags.

### Step 3: monitor runtime and peak RAM together

Use `/usr/bin/time -l -p` on macOS:

```bash
/usr/bin/time -l -p csubst analyze \
  --alignment_file alignment.fa \
  --rooted_tree_file tree.nwk \
  --foreground foreground.txt \
  --threads 4 \
  --branch_dist no \
  --calibrate_longtail no \
  --sub_tensor_backend sparse \
  --parallel_backend auto
```

Track:

- `real` (wall-clock runtime)
- `maximum resident set size` (peak RAM)

### Step 4: if scaling is poor

Try:

1. Keep `--parallel_backend multiprocessing` (or `auto`).
2. Tune chunk factors:
   - `--parallel_chunk_factor 1..4`
   - `--parallel_chunk_factor_reducer 2..8`
3. Compare dense and sparse reducer backends:
   - `--sub_tensor_backend dense`
   - `--sub_tensor_backend sparse`
   - `--sub_tensor_backend auto`

## Accuracy guardrails after tuning

After changing parallel settings, compare outputs from key configurations:

- dense vs sparse
- threads 1 vs threads N

For `csubst_cb_2.tsv`, check max absolute differences in:

- `omegaC*`
- core OC/EC/dN/dS columns
- branch-level substitution counters (`S_sub_*`, `N_sub_*`)

Expected behavior:

- `omegaC*` and core OC/EC/dN/dS should match exactly (or very closely if floating-point order differs).
- tiny differences in branch-level counters can occur due to accumulation order in parallel reductions.

## Known environment notes

- On some environments, process-based runs from inline Python (`python - <<'PY'`) can fail with spawn path errors.  
  Use script files or direct CLI commands for multiprocessing benchmarks.
- For reliable peak RAM on macOS, run `/usr/bin/time -l` outside heavily restricted sandboxes.

## Example benchmark matrix template

Use a table like this for reproducible reports:

| backend | threads | parallel_backend | real sec | peak RAM bytes |
|---|---:|---|---:|---:|
| dense | 1 | auto | ... | ... |
| dense | 2 | auto | ... | ... |
| sparse | 1 | auto | ... | ... |
| sparse | 2 | auto | ... | ... |

Keeping this matrix in issue comments makes regressions easy to detect across releases.
