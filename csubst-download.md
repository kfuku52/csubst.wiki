# csubst download

`csubst download` downloads and verifies shared model resources used by optional
CSUBST workflows. Downloading once lets later jobs reuse the managed local
cache.

## Available resources

- `vesm-35m` (default): model files for VESM-35M variant-effect scoring in
  `csubst sites`
- `prostt5`: ProstT5 model files used by 3Di workflows
- `all`: both resources

## Examples

```bash
# Download the default VESM-35M resource
csubst download

# Download a specific resource
csubst download --resource prostt5

# Prepare both resources
csubst download --resource all
```

Use `--no_download yes` to check that a resource is already available without
network access:

```bash
csubst download --resource vesm-35m --no_download yes
```

Use `--verify yes` to recompute SHA-256 checksums for an existing managed
resource:

```bash
csubst download --resource vesm-35m --verify yes
```

The model revisions are pinned by CSUBST. Existing valid files are reused rather
than downloaded again.

## Optional dependencies

The downloader and the consuming workflow need their corresponding optional
Python dependencies. For VESM-35M:

```bash
pip install 'csubst[vep]'
csubst download --resource vesm-35m
```

Run `csubst download -h` for common options or `csubst download
--help-advanced` to include cache-directory and lock controls.

## Related pages

- [Dependency](https://github.com/kfuku52/csubst/wiki/Dependency)
- [csubst sites](https://github.com/kfuku52/csubst/wiki/csubst-sites)
- [Preparing CSUBST inputs](https://github.com/kfuku52/csubst/wiki/Preparing-CSUBST-inputs)
