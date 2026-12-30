# environment-cuda (NVIDIA CUDA GPU)

NVIDIA CUDA variant of the bootstrap environment. Add it **on top of** the CPU base environment in [`../environment/`](../environment/): set up `environment` first, then add `environment-cuda` for CUDA builds of PyTorch and JAX.

| Target hardware | Required folders |
| --- | --- |
| CPU only | [`../environment/`](../environment/) |
| NVIDIA CUDA GPU (Linux) | [`../environment/`](../environment/) **plus** `environment-cuda/` (this folder) |
| Apple Silicon / Metal GPU (macOS) | [`../environment/`](../environment/) **plus** [`../environment-metal/`](../environment-metal/) |

## Contents

| File | Purpose |
| --- | --- |
| [`environment.yml`](./environment.yml) | Conda environment `environment-cuda`: Python `3.12.16`, PyTorch `2.5.1` with `pytorch-cuda=12.4` (cuDNN 9.1), JAX `0.4.35` with CUDA 12 `jaxlib` `0.4.34` |
| [`Dockerfile`](./Dockerfile) | GPU container image based on `nvidia/cuda:12.4.1-cudnn-runtime-ubuntu22.04` with micromamba 2.10.0 |
| [`install-gpu-tools.sh`](./install-gpu-tools.sh) | Optional `nvidia-smi` installer for Debian hosts with an NVIDIA GPU (supports `--dry-run`, exits `0` on CPU-only hosts; run by CI) |
| [`tests/`](./tests/) | Placeholder for CUDA-specific tests, excluded from CPU-only CI |

## Local Conda setup

```bash
# 1. CPU base environment
bash bootstrap/environment/environment/setup-environment.sh --recreate

# 2. CUDA environment from its YAML file
mamba env create -f bootstrap/environment/environment-cuda/environment.yml
# On a host without a CUDA driver, allow the solver to select CUDA builds:
CONDA_OVERRIDE_CUDA="12.4" mamba env create -f bootstrap/environment/environment-cuda/environment.yml

# 3. Optional: nvidia-smi on a Debian host with an NVIDIA GPU
bash bootstrap/environment/environment-cuda/install-gpu-tools.sh --dry-run
```

Run code with the CUDA interpreter explicitly, for example `conda run -n environment-cuda python ...`.

## Docker

Build from the repository root. Running with GPU access requires an NVIDIA GPU host and the NVIDIA Container Toolkit.

```bash
docker build -f bootstrap/environment/environment-cuda/Dockerfile -t embeddings-env-cuda .
docker run --rm --gpus all embeddings-env-cuda
```

The default command prints Python, PyTorch, and JAX versions and CUDA availability. The build itself does not require a GPU.

## CI

GitHub Actions CI (`Bootstrap Validation`) runs on CPU-only runners and installs only [`../environment/`](../environment/). It runs `install-gpu-tools.sh` as a check (it exits `0` without a GPU) but does not create `environment-cuda` and does not build this Dockerfile.
