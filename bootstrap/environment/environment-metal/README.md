# environment-metal (Apple Silicon / Metal)

Apple Silicon variant of the bootstrap environment: native macOS Conda on Apple Silicon, with the Metal / MPS GPU backends. Add it **on top of** the CPU base environment in [`../environment/`](../environment/): set up `environment` first, then add `environment-metal`.

| Target hardware | Required folders |
| --- | --- |
| CPU only | [`../environment/`](../environment/) |
| NVIDIA CUDA GPU (Linux) | [`../environment/`](../environment/) **plus** [`../environment-cuda/`](../environment-cuda/) |
| Apple Silicon / Metal GPU (macOS) | [`../environment/`](../environment/) **plus** `environment-metal/` (this folder) |

## Contents

| File | Purpose |
| --- | --- |
| [`environment.yml`](./environment.yml) | Scaffold for the Conda environment `environment-metal` (`conda-forge`, `nodefaults`, no dependencies yet) |
| [`tests/`](./tests/) | Placeholder for Metal-specific tests |

## Why there is no Dockerfile

Linux Docker containers do not expose the Apple Metal GPU, so this variant targets a native macOS Conda setup rather than a Docker image.

## Planned local setup (native macOS Conda)

```bash
# 1. CPU base environment
bash bootstrap/environment/environment/setup-environment.sh --recreate

# 2. Metal environment, once its dependencies are defined
mamba env create -f bootstrap/environment/environment-metal/environment.yml
```

## CI

This variant is not installed by GitHub Actions CI, which runs on Linux CPU-only runners with [`../environment/environment.yml`](../environment/environment.yml).
