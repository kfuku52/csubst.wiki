# Ancestral state tree plots

`csubst analyze` can optionally generate per-site ancestral-state tree PDFs.
This is useful for quickly inspecting site-wise state uncertainty on internal
branches.

## Related options

- `--plot_state_aa yes|no` (default: `no`)
- `--plot_state_codon yes|no` (default: `no`)

Both options can generate many files (roughly one PDF per codon site per
trait), so they are usually enabled only for focused inspection runs.

## Output directories and file names

When enabled, `csubst analyze` writes:

- `csubst_plot_state_aa/`
- `csubst_plot_state_codon/`

Each PDF is named as:

- `csubst_state_<trait>_aa_<site>.pdf`
- `csubst_state_<trait>_codon_<site>.pdf`

`<site>` is 1-based and zero-padded.

## What is shown

- `--plot_state_aa yes`:
  ancestral amino-acid states are shown with posterior-aware logos on internal
  nodes (frequency information retained), while leaves reflect observed states.
- `--plot_state_codon yes`:
  codon-state trees are written in the same per-site format.

## Example figure

PGK amino-acid example (alignment site 323; rendered from `--plot_state_aa` output):

![Ancestral state plot example (PGK site 323)](ancestral-state-plot-example-pgk-site323.png)

PGK codon example (alignment site 417; rendered from `--plot_state_codon` output):

![Ancestral codon state plot example (PGK site 417)](ancestral-state-plot-example-pgk-codon-site417.png)

## Performance notes

State-tree plotting uses the standard parallel controls:

- `--threads`
- `--parallel_backend`
- `--parallel_chunk_factor`

For large alignments, using multiple threads can reduce wall time, but output
volume can still be substantial.
