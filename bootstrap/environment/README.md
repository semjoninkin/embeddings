# Environment

Verified runtime, hardware, and toolchain specification for the bootstrap pipeline (`bootstrap/environment`), recorded on December 27, 2026. This document separates the local system Python installation, the local Miniforge3 Conda environments, and the GitHub-hosted CI runner used by [`.github/workflows/validation.yml`](../../.github/workflows/validation.yml). The directory is organized into three variant folders:

```text
bootstrap/environment/
├── README.md
├── sync-conda-environments.sh                 # shared; scans */environment.yml
├── environment/
│   ├── environment.yml                        # name: environment (CPU, used in CI and Docker)
│   ├── Dockerfile
│   ├── setup-environment.sh
│   ├── install-toolchain.sh
│   └── tests/                                 # package and SageMath tests (14 tests)
├── environment-cuda/
│   ├── environment.yml                        # name: environment-cuda (NVIDIA CUDA, not used in CI)
│   ├── Dockerfile                             # nvidia/cuda:12.4.1-cudnn-runtime-ubuntu22.04 + micromamba 2.10.0
│   ├── install-gpu-tools.sh
│   └── tests/                                 # placeholder for CUDA-specific tests
└── environment-metal/
    ├── environment.yml                        # name: environment-metal (Apple Silicon placeholder)
    ├── README.md
    └── tests/                                 # placeholder for Metal-specific tests
```

## Which environment to use

`bootstrap/environment/environment/` is the base CPU environment and is always used. GPU variants are added **on top of** it; they never replace it.

| Target hardware | Folders to use | Conda environments | Container |
| --- | --- | --- | --- |
| CPU only | [`environment/`](./environment/) | `environment` | [`environment/Dockerfile`](./environment/Dockerfile) |
| NVIDIA CUDA GPU (Linux) | [`environment/`](./environment/) **plus** [`environment-cuda/`](./environment-cuda/) | `environment` and `environment-cuda` | [`environment/Dockerfile`](./environment/Dockerfile) for CPU work, [`environment-cuda/Dockerfile`](./environment-cuda/Dockerfile) for GPU work |
| Apple Silicon / Metal GPU (macOS) | [`environment/`](./environment/) **plus** [`environment-metal/`](./environment-metal/) | `environment` and `environment-metal` | None: Linux Docker containers cannot access the Apple Metal GPU, so Metal uses native macOS Conda |

- **CPU only:** take everything from `bootstrap/environment/environment/`: [`environment.yml`](./environment/environment.yml) (`name: environment`), [`Dockerfile`](./environment/Dockerfile), [`setup-environment.sh`](./environment/setup-environment.sh), [`install-toolchain.sh`](./environment/install-toolchain.sh), and the 14 tests in [`tests/`](./environment/tests/).
- **NVIDIA CUDA:** set up the CPU base from `bootstrap/environment/environment/` first, then add `bootstrap/environment/environment-cuda/`: [`environment.yml`](./environment-cuda/environment.yml) (`name: environment-cuda`, CUDA builds of PyTorch and JAX), [`Dockerfile`](./environment-cuda/Dockerfile), [`install-gpu-tools.sh`](./environment-cuda/install-gpu-tools.sh) (optional `nvidia-smi`), and [`tests/`](./environment-cuda/tests/) (placeholder for CUDA-specific tests).
- **Apple Silicon / Metal:** set up the CPU base from `bootstrap/environment/environment/` first, then add `bootstrap/environment/environment-metal/`: [`environment.yml`](./environment-metal/environment.yml) (`name: environment-metal`, scaffold), [`README.md`](./environment-metal/README.md), and [`tests/`](./environment-metal/tests/) (placeholder for Metal-specific tests).

Shared by all variants: [`sync-conda-environments.sh`](./sync-conda-environments.sh) (checks local Conda environment names against every `*/environment.yml`) and the mathematical validation tests in [`bootstrap/validation/tests/`](../validation/tests/) (6 tests). The 20-test bootstrap suite is the 14 tests in `bootstrap/environment/environment/tests` plus the 6 tests in `bootstrap/validation/tests`.

The CPU base environment (without GPU) is declared in [`environment/environment.yml`](./environment/environment.yml) with `name: environment` and is used in CI. The separate GPU-only `environment-cuda` environment is declared in [`environment-cuda/environment.yml`](./environment-cuda/environment.yml) and is not used in CI. The `environment-metal` folder is a placeholder for Apple Silicon (macOS Metal / MPS) native Conda setup; see [`environment-metal/README.md`](./environment-metal/README.md). Mathematical validation tests remain in [`bootstrap/validation/tests/`](../validation/tests/).

## Local working environment

### OS & hardware

| Component | Verified value |
| --- | --- |
| Operating system | Debian GNU/Linux 13 (`trixie`, `13.8`) |
| Kernel | Linux `6.12.115+` (`x86_64`) |
| CPU | 8 vCPUs — Intel Xeon Processor (8 cores, 1 thread per core, `x86_64`) |
| Memory / swap | `15 GiB` RAM (`0 B` swap) |
| Disk capacity | `/` `128 GiB` (~`122 GiB` available), `/workspace` `125 GiB` (~`103 GiB` available) |
| GPU / CUDA | None (`nvidia-smi` not installed; CPU-only environment) |

### System runtimes & CLI toolchains

| Tool | Location | Verified version | Scope |
| --- | --- | --- | --- |
| `python3` | `/usr/bin/python3` | CPython `3.13.5` (`GCC 14.2.0`) | System |
| `pip3` | `/usr/bin/pip3` | `25.1.1` | System |
| `conda` | `/workspace/miniforge3/bin/conda` | `26.11.0` | Miniforge3 (`conda-forge` default) |
| `mamba` | `/workspace/miniforge3/bin/mamba` | `2.10.0` | Miniforge3 (`conda-forge` default) |
| `node` | `/usr/local/bin/node` | `v24.22.3` | System (not Conda) |
| `npm` | `/usr/local/bin/npm` | `11.21.1` | System (not Conda) |
| `git` | `/usr/bin/git` | `2.47.3` | System |
| `gh` | `/usr/local/bin/gh` | `2.103.0` (`2026-10-21`) | System |
| `gcc` | `/usr/bin/gcc` | `14.2.0` (`Debian 14.2.0-19`) | System |
| `g++` | `/usr/bin/g++` | `14.2.0` (`Debian 14.2.0-19`) | System |
| `clang` | `/usr/bin/clang` | `19.1.7` (`Debian 19.1.7-3+b1`) | System |
| `gfortran` | `/usr/bin/gfortran` | `14.2.0` (`Debian 14.2.0-19`) | System |
| `cmake` | `/usr/bin/cmake` | `3.31.6` | System |
| `make` | `/usr/bin/make` | `4.4.1` (`GNU Make`) | System |
| `pkg-config` | `/usr/bin/pkg-config` | `1.8.1` | System |
| `ninja` (`ninja-build`) | `/usr/bin/ninja` | `1.12.1` | System |

Miniforge3 is installed outside the repository at `/workspace/miniforge3` and is not tracked by Git.

### System Python (`/usr/bin/python3`, CPython `3.13.5`)

Installed globally on the host OS (no `gmpy2`; `mpmath` uses pure Python):

| Package / Backend | Version | Notes |
| --- | --- | --- |
| `numpy` | `2.5.5` | `scipy-openblas 0.3.34.237.2` (BLAS & LAPACK) |
| `scipy` | `1.18.1` | Scientific routines and linear algebra |
| `matplotlib` | `3.11.2` | Diagnostic 2D plots and rainbow diagrams |
| `mpmath` | `1.4.1` | `mpmath.libmp.BACKEND == "python"` (pure Python) |
| `pytest` | `9.2.0` | Automated test runner |
| `pandas` | `3.0.6` | Host OS Python only (managed explicitly as `3.1.2` in Conda `environment`) |
| `pillow` | `13.0.0` | Host OS Python (`matplotlib` dependency; also explicit in Conda `environment`) |

### Conda environment: `environment` (`/workspace/miniforge3/envs/environment`)

Managed via Miniforge3 and declared in [`environment/environment.yml`](./environment/environment.yml) (`name: environment`):

```yaml
name: environment
channels:
  - conda-forge
  - nodefaults
dependencies:
  - python=3.12.16
  - pip=26.3.1
  - numpy=2.5.5
  - scipy=1.18.1
  - matplotlib=3.11.2
  - pandas=3.1.2
  - pillow=12.3.0
  - mpmath=1.4.1
  - gmpy2=2.3.2
  - sympy=1.14.0
  - numba=0.68.1
  - cython=3.3.2
  - networkx=3.7
  - sage=10.10
  - pytest=9.2.0
```

Create or recreate and verify locally with a single command:

```bash
bash bootstrap/environment/environment/setup-environment.sh --recreate
```

Verified package versions inside `/workspace/miniforge3/envs/environment` (recreated cleanly from `environment/environment.yml` via `setup-environment.sh --recreate`; disk footprint `6.4 GiB`):

| Component | Installed version | Channel / notes |
| --- | --- | --- |
| Python | `3.12.16` (`GCC 15.3.0`) | `conda-forge` (matches GitHub Actions CI runner) |
| `pip` | `26.3.1` | `conda-forge` |
| `numpy` | `2.5.5` | `conda-forge`, OpenBLAS `0.3.34` (BLAS & LAPACK) |
| `scipy` | `1.18.1` | `conda-forge` |
| `matplotlib` | `3.11.2` | `conda-forge` |
| `pandas` | `3.1.2` | `conda-forge` (tabular data) |
| `pillow` | `12.3.0` | `conda-forge` (image I/O, pinned `<13` for `sage=10.10` compatibility) |
| `mpmath` | `1.4.1` | `conda-forge` |
| `gmpy2` | `2.3.2` (`GMP 6.3.0`, `MPFR 4.2.2`, `MPC 1.4.1`) | `conda-forge` |
| `sympy` | `1.14.0` | `conda-forge` (symbolic mathematics) |
| `numba` | `0.68.1` (`llvmlite 0.50.0`) | `conda-forge` (JIT compilation) |
| `cython` | `3.3.2` | `conda-forge` (C extensions) |
| `networkx` | `3.7` | `conda-forge` (graph algorithms) |
| `sage` | `10.10` (`sagelib 10.10`) | `conda-forge` (SageMath symbolic and modular-form engine) |
| `pytest` | `9.2.0` | `conda-forge` |
| `mpmath` arithmetic backend | `gmpy` (`gmpy2 2.3.2`) | Native GMP/MPFR/MPC bignum backend active |

### Conda environment: `environment-cuda` (NVIDIA CUDA, added on top of `environment`)

Declared in [`environment-cuda/environment.yml`](./environment-cuda/environment.yml). This is a **separate environment for NVIDIA GPU machines**, used **in addition to** the CPU base `environment`. It is **not used in GitHub Actions CI**: the `Bootstrap Validation` workflow installs only the CPU environment from [`environment/environment.yml`](./environment/environment.yml). The local host is CPU-only (no GPU, no CUDA driver), so the CUDA builds below import and run on CPU here; `torch.cuda.is_available()` is `False` and JAX reports the `cpu` backend.

Purpose: hold the CUDA-enabled builds of PyTorch and JAX apart from the CPU `environment` environment, so the bootstrap validation environment stays small and unchanged.

Created locally with Miniforge3 `mamba` (verified on December 27, 2026):

```bash
# 1. Base environment: Python 3.12.16 + pip from conda-forge
/workspace/miniforge3/bin/mamba create -y -n environment-cuda --override-channels -c conda-forge python=3.12.16 pip

# 2. CUDA 12.4 PyTorch from the pytorch conda channel
CONDA_OVERRIDE_CUDA="12.4" /workspace/miniforge3/bin/mamba install -y -n environment-cuda -c pytorch -c nvidia -c conda-forge pytorch pytorch-cuda=12.4

# 3. JAX with CUDA 12 jaxlib from conda-forge
CONDA_OVERRIDE_CUDA="12.4" /workspace/miniforge3/bin/mamba install -y -n environment-cuda --override-channels -c conda-forge "jaxlib=*=*cuda12*" jax
```

On a GPU machine, the same file can be used directly:

```bash
mamba env create -f bootstrap/environment/environment-cuda/environment.yml
```

Activate with:

```bash
mamba activate environment-cuda
# or, without activation:
/workspace/miniforge3/envs/environment-cuda/bin/python
```

`CONDA_OVERRIDE_CUDA="12.4"` lets the solver select CUDA builds on this host, which has no CUDA driver.

Verified versions inside `/workspace/miniforge3/envs/environment-cuda` (lightweight import and version checks only):

| Component | Installed version | Source / notes |
| --- | --- | --- |
| Python | `3.12.16` (`GCC 15.3.0`) | `conda-forge` |
| `pip` | `26.3.1` | `conda-forge` (no pip packages installed) |
| `numpy` | `2.5.5` | `conda-forge` |
| `scipy` | `1.18.1` | `conda-forge` |
| PyTorch (`torch`) | `2.5.1` (`torch.version.cuda == "12.4"`, cuDNN `9.1.0`) | `pytorch` conda channel, build `py3.12_cuda12.4_cudnn9.1.0_0`, with `pytorch-cuda=12.4`; `torch.cuda.is_available()` is `False` on this CPU-only host |
| `jax` | `0.4.35` | `conda-forge` |
| `jaxlib` | `0.4.34` | `conda-forge`, CUDA 12 build `cuda120py312h9b6c45b_200`; `jax.default_backend()` is `cpu` on this host |

All packages in `environment-cuda` come from Conda channels (`conda-forge`, `pytorch`, `nvidia`); no pip wheels were used. The CPU `environment` environment was not modified (`torch`, `jax`, and `jaxlib` remain absent there).

#### CUDA Docker image

[`environment-cuda/Dockerfile`](./environment-cuda/Dockerfile) builds a GPU container image:

- **Base image:** `nvidia/cuda:12.4.1-cudnn-runtime-ubuntu22.04` (official NVIDIA CUDA 12.4.1 runtime with cuDNN, matching `pytorch-cuda=12.4` and the cuDNN 9.1 PyTorch build).
- **Package manager:** `micromamba` 2.10.0, copied from `mambaorg/micromamba:2.10.0-debian13-slim` (same version as the CPU image), running as the non-root user `mambauser`.
- **Environment:** created strictly from `bootstrap/environment/environment-cuda/environment.yml` with `CONDA_OVERRIDE_CUDA="12.4"`, so the CUDA builds are selected even when the build host has no GPU.
- **Build-time check:** asserts Python `3.12.16`, PyTorch `2.5.1`, `torch.version.cuda == "12.4"`, and JAX `0.4.35`; no GPU is required to build.
- **Healthcheck:** checks Python `3.12.16` and imports `torch` and `jax` (does not require a GPU).
- **Default command:** prints Python, PyTorch, and JAX versions, the PyTorch CUDA build, `torch.cuda.is_available()`, the JAX default backend, and the JAX devices.

Build from the repository root and run on an NVIDIA GPU host with the NVIDIA Container Toolkit installed:

```bash
docker build -f bootstrap/environment/environment-cuda/Dockerfile -t embeddings-env-cuda .
docker run --rm --gpus all embeddings-env-cuda
# Interactive shell inside the CUDA environment:
docker run --rm -it --gpus all embeddings-env-cuda micromamba run -n environment-cuda bash
```

Without `--gpus all` the same image still starts, but PyTorch and JAX run on CPU. The CUDA image is not built or run by GitHub Actions CI, because the GitHub-hosted runners are CPU-only.

### CPU Docker image

[`environment/Dockerfile`](./environment/Dockerfile) builds the CPU container image from `mambaorg/micromamba:2.10.0-debian13-slim` and [`environment/environment.yml`](./environment/environment.yml). It installs the same native build toolchain as `install-toolchain.sh`, verifies Python `3.12.16`, the `gmpy` mpmath backend, Pillow `12.3.0`, and SageMath `10.10`, and defines a healthcheck. Its default command runs the full 20-test bootstrap suite:

```bash
docker build -f bootstrap/environment/environment/Dockerfile -t embeddings-env .
docker run --rm embeddings-env
# Override the default command, for example to open a shell:
docker run --rm -it embeddings-env micromamba run -n environment bash
```

GitHub Actions CI builds this image as `embeddings-env:ci`, runs the same default command inside the container, scans the built image for verified secrets with TruffleHog, and on `push` publishes it to `ghcr.io/semjoninkin/embeddings`.

### Apple Silicon / Metal (macOS)

[`environment-metal/`](./environment-metal/) is a placeholder for Apple Silicon Macs using the Metal / MPS GPU backends. It is used **in addition to** the CPU base `environment`. Linux Docker containers cannot access the Apple Metal GPU, so this variant targets native macOS Conda and has no Dockerfile. [`environment-metal/environment.yml`](./environment-metal/environment.yml) (`name: environment-metal`) currently declares only `conda-forge` and `nodefaults` with no dependencies; see [`environment-metal/README.md`](./environment-metal/README.md).

## CI validation environment (GitHub Actions)

Automated validation runs on GitHub-hosted runners via [`.github/workflows/validation.yml`](../../.github/workflows/validation.yml) (`Bootstrap Validation`) in two jobs: `Bootstrap Tests (50-digit mpmath)` (Conda) and `Docker Image Build & Test (environment)` (CPU Docker image). Both jobs use only the CPU base `bootstrap/environment/environment/`; the CUDA and Metal variants are not built or tested in CI. Values below were verified against green run `#52116004858` on `environment`:

| Component | Setting / Verified value | Notes |
| --- | --- | --- |
| Runner | `ubuntu-latest` (GitHub-hosted, `x86_64`) | Triggers on `push`, `pull_request`, `workflow_dispatch`; `defaults.run.shell: bash -el {0}` |
| Concurrency | `bootstrap-validation-${{ github.ref }}` | Cancels superseded in-progress runs on the same branch |
| Environment setup | `mamba-org/setup-micromamba@v3` | Installs from [`environment/environment.yml`](./environment/environment.yml) (`conda-forge`, `nodefaults`) with `cache-environment: true` |
| Python | `3.12.16` | Pinned in [`environment/environment.yml`](./environment/environment.yml) and verified explicitly in CI |
| Actions Node runtime | Node.js 24 | `actions/checkout@v7`, `mamba-org/setup-micromamba@v3`, `actions/upload-artifact@v7` (zero warnings) |
| Dependencies | [`environment/environment.yml`](./environment/environment.yml) | Single source of truth (13 pinned packages including `sage=10.10` and `pillow=12.3.0`, plus `python=3.12.16`, `pip=26.3.1`), identical to local Conda `environment` |
| System toolchain check | `Verify system build toolchain` | Verifies `--version` and exit code for `gcc`, `g++`, `gfortran`, `cmake`, `make`, `pkg-config`, `ninja` (fails CI if missing) |
| Optional GPU tools check | `Verify optional GPU tools` | Runs `bash bootstrap/environment/environment-cuda/install-gpu-tools.sh` (exits `0` cleanly on CPU-only runners) |
| Setup script check | `Verify setup-environment.sh dry-run` | Runs `bash bootstrap/environment/environment/setup-environment.sh --dry-run --recreate` |
| Runtime check | `Verify Python, mpmath, Pillow, and SageMath` | Asserts `Python 3.12.16`, `mpmath.libmp.BACKEND == "gmpy"`, `Pillow 12.3.0`, and `SageMath 10.10` (`sage --version` and `import sage.all`) before running tests |
| Standalone checks | `kms_landau_check.py`, `euler_vs_virasoro_check.py` | Both scripts in [`bootstrap/validation/artifacts/`](../validation/artifacts/) are executed directly |
| Test suite | `pytest -v -rs --junitxml=bootstrap-junit.xml bootstrap/environment/environment/tests bootstrap/validation/tests` | Runs the 14 tests in `environment/tests` and the 6 tests in `bootstrap/validation/tests` (CUDA and Metal test folders are excluded); publishes Markdown Step Summary and uploads `bootstrap-junit-report` |

The second job, `Docker Image Build & Test (environment)`, checks out the repository, sets up Docker Buildx (`docker/setup-buildx-action@v4.4.1`), and builds the CPU image `embeddings-env:ci` from `bootstrap/environment/environment/Dockerfile` with `docker/build-push-action@v7.4.0` (`load: true`, `push: false`, GitHub Actions layer cache `cache-from: type=gha` and `cache-to: type=gha,mode=max`). It then prints the image size with `docker images embeddings-env:ci` and runs `docker run --rm embeddings-env:ci`, which executes `pytest -v -rs bootstrap/environment/environment/tests bootstrap/validation/tests` inside the container (20 tests). After the tests pass, TruffleHog `3.101.0` scans the built image (`docker://embeddings-env:ci`, `--results=verified --fail --fail-on-scan-errors`) and fails the job if a verified secret is found or the scan cannot complete. Only after the tests and the secret scan succeed, and only on `push` events, the job logs in to `ghcr.io` and pushes the same tested image as `ghcr.io/semjoninkin/embeddings:<full commit SHA>` and `ghcr.io/semjoninkin/embeddings:latest`. The CUDA Dockerfile is not built in CI.

## Local deployment steps

Follow these steps when setting up or updating a local Debian host before activating a Conda environment:

1. Install Miniforge3 (`conda` / `mamba`).
2. Install the native system build toolchain using [`bootstrap/environment/environment/install-toolchain.sh`](./environment/install-toolchain.sh): preview with `--dry-run`, then run without flags to install via `apt`.
3. Run `./bootstrap/environment/sync-conda-environments.sh` (dry-run by default) to check local Conda environment names against `bootstrap/environment/*/environment.yml`.
4. If legacy names are reported, run `./bootstrap/environment/sync-conda-environments.sh --apply` to rename them via `conda rename`.
5. Provision or cleanly recreate `environment` and run the full verification suite in one command: `bash bootstrap/environment/environment/setup-environment.sh --recreate`.

Execution rules for scripts and local commands:

- **Explicit Python interpreter:** any Python script or command must explicitly invoke the interpreter from the Conda `environment` environment (via `conda run -n environment python ...` or the direct path `/workspace/miniforge3/envs/environment/bin/python`), never relying on the default `python3` in `PATH`, because the host has multiple Python installations (system Python, Conda `base`, and project environments).
- **Fail-fast command chains:** all command chains in scripts and local shell invocations must use `set -e` (or `set -euo pipefail`) or `&&` so execution stops immediately on the first error without continuing after a failure.

### System toolchain

[`bootstrap/environment/environment/install-toolchain.sh`](./environment/install-toolchain.sh) verifies that the host OS is Debian (`/etc/os-release`), installs the native build packages (`gcc`, `g++`, `clang`, `gfortran`, `cmake`, `make`, `pkg-config`, `ninja-build`) via `sudo apt-get install -y`, and finishes with a `--version` smoke test for every utility (`gcc`, `g++`, `clang`, `gfortran`, `cmake`, `make`, `pkg-config`, `ninja`).

- **Preview (dry-run, no system changes):**
  ```bash
  ./bootstrap/environment/environment/install-toolchain.sh --dry-run
  ```
- **Install and run smoke test:**
  ```bash
  ./bootstrap/environment/environment/install-toolchain.sh
  ```

### Single-command environment setup and verification

[`bootstrap/environment/environment/setup-environment.sh`](./environment/setup-environment.sh) provides a single fail-fast (`set -euo pipefail`) entry point to create or cleanly recreate a local Conda environment from its YAML file, run `sync-conda-environments.sh` and `install-gpu-tools.sh`, verify `Python 3.12.16`, `mpmath.libmp.BACKEND == "gmpy"`, `Pillow 12.3.0`, and `SageMath 10.10`, execute the standalone validation scripts and `pytest -v -rs bootstrap/environment/environment/tests bootstrap/validation/tests`, and report the resulting disk footprint.

- **Preview (dry-run, no changes made):**
  ```bash
  bash bootstrap/environment/environment/setup-environment.sh --dry-run --recreate
  ```
- **Clean recreate from YAML and full verification:**
  ```bash
  bash bootstrap/environment/environment/setup-environment.sh --recreate
  ```
- **Options:** `--env <name>` (default `environment`), `--recreate`, `--skip-tests`, `--dry-run`.

### Synchronizing local Conda environment names

[`bootstrap/environment/sync-conda-environments.sh`](./sync-conda-environments.sh) checks every YAML file in `bootstrap/environment/` and its variant subfolders (`*/environment.yml`) against `conda env list` and synchronizes local Conda environment names with the `name:` field in each YAML file. It never deletes or recreates environments; it only reports missing environments (with the `conda env create -f` command) and renames legacy local environment names via `conda rename`. After the sync check, the script runs a strict built-in smoke test confirming that every declared environment exists in `conda env list`, runs exact `Python 3.12.16`, and uses `mpmath.libmp.BACKEND == "gmpy"` (exiting `0` on success and non-zero on any mismatch).

- **Dry-run (default, no changes made):**
  ```bash
  ./bootstrap/environment/sync-conda-environments.sh
  ```
- **Apply renames:**
  ```bash
  ./bootstrap/environment/sync-conda-environments.sh --apply
  ```
- **Custom Conda binary (optional):** set `CONDA_BIN=/path/to/conda` if `conda` is not on `PATH` or in a standard location.

## SageMath status

- **Current state:** SageMath `10.10` (`sage=10.10` from `conda-forge`) is **installed and verified** in both the local Conda `environment` environment and GitHub Actions CI (`sage --version` and `import sage.all` pass alongside `Python 3.12.16`, `mpmath 1.4.1` with `gmpy` backend, and `pillow 12.3.0`).
- **SageMath tests:** the former `pending Sage` stub was replaced by the 3 SageMath validation tests in [`bootstrap/environment/environment/tests/test_sage_validation.py`](./environment/tests/test_sage_validation.py) (runtime smoke, SL(2, Z) and the theta subgroup, eta quotient and theta series up to q^20).

## Not installed in environment

Components intentionally absent from the CPU Conda `environment` environment and this CPU-only host; the separate GPU-only [`environment-cuda`](#conda-environment-environment-cuda-gpu-only) environment is documented above.

- **`torch`, `jax`:** ML frameworks not installed in the CPU Conda `environment` environment or in the host OS Python (`/usr/bin/python3`); both are installed in [`environment-cuda`](#conda-environment-environment-cuda-gpu-only).
- **`nvidia-smi` / CUDA:** CPU-only host with no NVIDIA GPU; on Debian hosts with an NVIDIA GPU, `nvidia-smi` can be installed optionally via [`bootstrap/environment/environment-cuda/install-gpu-tools.sh`](./environment-cuda/install-gpu-tools.sh) (supports `--dry-run`, exits `0` on CPU-only hosts).


## Deployment strategy (planned)

- **Blue-green deployment:** not implemented and not currently needed at the bootstrap stage; planned for future adoption.

## Lightweight environment (planned)

- **Gentoo source-built environment (deferred):** future idea to compile all `environment` packages manually from source on Gentoo for minimal footprint; deferred and not a current priority.
