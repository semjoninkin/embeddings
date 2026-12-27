# Environment

Verified runtime, hardware, and toolchain scan for the bootstrap pipeline (`bootstrap/environment`), recorded on December 27, 2026. This document captures both the local working environment and the GitHub-hosted CI runner used by [`.github/workflows/validation.yml`](../../.github/workflows/validation.yml).

## Local working environment (scanned December 27, 2026)

### OS & hardware

| Component | Scanned value |
| --- | --- |
| Operating system | Debian GNU/Linux 13 (`trixie`, `13.8`) |
| Kernel | Linux `6.12.115+` (`x86_64`) |
| CPU | 8 vCPUs — Intel Xeon Processor (8 cores, 1 thread per core, `x86_64`) |
| Memory / swap | `15 GiB` RAM (`0 B` swap) |
| Disk capacity | `/` `128 GiB` (~`122 GiB` available), `/workspace` `125 GiB` (~`103 GiB` available) |
| GPU / CUDA | None (`nvidia-smi` not installed; CPU-only environment) |

### Runtimes & CLI toolchains

| Tool | Location | Scanned version |
| --- | --- | --- |
| `python3` | `/usr/bin/python3` | CPython `3.13.5` (built with `GCC 14.2.0`) |
| `pip3` | `/usr/bin/pip3` | `25.1.1` |
| `node` | `/usr/local/bin/node` | `v24.22.3` |
| `npm` | `/usr/local/bin/npm` | `11.21.1` |
| `git` | `/usr/bin/git` | `2.47.3` |
| `gh` | `/usr/local/bin/gh` | `2.103.0` (`2026-10-21`) |
| `gcc` | `/usr/bin/gcc` | `14.2.0` (`Debian 14.2.0-19`) |

### Numerical backends & installed Python packages

| Package / Backend | Scanned value | Role |
| --- | --- | --- |
| `numpy` | `2.5.5` | Array numerical computations (seed and bridge scripts) |
| `scipy` | `1.18.1` | Scientific routines and linear algebra |
| `matplotlib` | `3.11.2` | Diagnostic 2D plots and rainbow diagrams |
| `mpmath` | `1.4.1` | Arbitrary-precision arithmetic (50-digit validation at `mp.dps = 65`) |
| `pytest` | `9.2.0` | Automated test runner for `bootstrap/` |
| `pandas` | `3.0.6` | Installed locally (not declared in `requirements.txt`) |
| `pillow` | `13.0.0` | Image I/O (also installed as a `matplotlib` dependency) |
| `mpmath` arithmetic backend | `python` (pure Python) | `gmpy2` is not installed |
| `numpy` BLAS / LAPACK | `scipy-openblas 0.3.34.237.2` | Bundled OpenBLAS for both BLAS and LAPACK |

### Not installed locally (explicitly verified absent)

- **Computer algebra & symbolic / JIT / acceleration (system Python):** `sage` (SageMath), `sympy`, `gmpy2` (now provisioned inside the Conda `embeddings` environment; see [Conda baseline environment](#conda-baseline-environment-provisioned-december-27-2026)), `numba`, `cython`, `networkx`, `torch`, `jax`
- **Environment managers & containers:** `docker` (note: `conda` and `mamba` were absent at scan time and have since been provisioned locally via Miniforge3; see [Conda baseline environment](#conda-baseline-environment-provisioned-december-27-2026))
- **Native build tools (beyond `gcc`):** `g++`, `gfortran`, `cmake`, `make`, `pkg-config`

## CI validation environment (GitHub Actions)

Automated validation runs on GitHub-hosted runners via [`.github/workflows/validation.yml`](../../.github/workflows/validation.yml) (`Bootstrap Validation`, job `Bootstrap Tests (50-digit mpmath)`). Values below were verified against green run `#52091710379` on `bootstrap`:

| Component | Setting / Verified value | Notes |
| --- | --- | --- |
| Runner | `ubuntu-latest` (GitHub-hosted, `x86_64`) | Runner Image `20261214.36.1`; triggers on `push`, `pull_request`, `workflow_dispatch` |
| Concurrency | `bootstrap-validation-${{ github.ref }}` | Cancels superseded in-progress runs on the same branch |
| Python | `3.12.16` (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python`) | Requested as `3.12` via `actions/setup-python@v7` with `cache: "pip"` |
| Actions Node runtime | Node.js 24 | `actions/checkout@v7`, `actions/setup-python@v7`, `actions/upload-artifact@v7` (zero warnings) |
| Dependencies | [`requirements.txt`](../../requirements.txt) | Installed: `numpy 2.5.5`, `scipy 1.18.1`, `matplotlib 3.11.2`, `mpmath 1.4.1`, `pytest 9.2.0` |
| Standalone checks | `kms_landau_check.py`, `euler_vs_virasoro_check.py` | Both scripts in [`bootstrap/validation/artifacts/`](../validation/artifacts/) are executed directly |
| Test suite | `pytest -v -rs --junitxml=bootstrap-junit.xml bootstrap/` | Auto-discovers tests under `bootstrap/`; publishes Markdown Step Summary and uploads `bootstrap-junit-report` |

## SageMath status (`pending Sage`)

- **Current state:** SageMath (`sage`) is **not installed** in either the local working environment or the GitHub-hosted `ubuntu-latest` runner.
- **Stub test:** [`bootstrap/validation/tests/test_sage_pending.py`](../validation/tests/test_sage_pending.py) is intentionally kept as a `SKIPPED` test with reason `pending Sage`. It appears explicitly in `pytest -rs` output and in the GitHub Actions Step Summary without blocking the mandatory 50-digit `mpmath` checks.
- **Planned next step:** Provision a reproducible SageMath setup here in `bootstrap/environment/` (for local runs and CI) and replace the `pending Sage` stub with live symbolic checks (Dedekind eta quotient, exact `q`-expansion, and `SL(2, ℤ)` modular transformations).

## Conda baseline environment (provisioned December 27, 2026)

A Conda Python environment was provisioned locally to mirror the `requirements.txt` dependency set and enable native GMP/MPFR/MPC bignum acceleration for `mpmath` via `gmpy2`. SageMath remains pending.

### Miniforge3 installation

| Component | Value |
| --- | --- |
| Distribution | Miniforge3 (Linux-x86_64, latest release from `conda-forge/miniforge`) |
| Install path | `/workspace/miniforge3` |
| `conda` | `26.11.0` (`/workspace/miniforge3/bin/conda`) |
| `mamba` | `2.10.0` (`/workspace/miniforge3/bin/mamba`) |
| Default channel | `conda-forge` |

The installer script was removed after installation. Miniforge3 lives outside the repository and is not tracked by Git.

### Environment specification

The environment is declared in [`environment.yml`](./environment.yml):

```yaml
name: embeddings
channels:
  - conda-forge
  - nodefaults
dependencies:
  - python=3.12
  - pip
  - numpy
  - scipy
  - matplotlib
  - mpmath
  - gmpy2
  - pytest
```

It was created with:

```bash
/workspace/miniforge3/bin/mamba env create -f bootstrap/environment/environment.yml
```

### Created `embeddings` environment

Location: `/workspace/miniforge3/envs/embeddings`. Verified by a lightweight import and version check only (no test suite or calculation scripts were run):

| Component | Installed version | Channel / build |
| --- | --- | --- |
| Python | `3.12.16` (`[GCC 15.3.0]`) | `conda-forge` |
| `pip` | `26.3.1` | `conda-forge` |
| `numpy` | `2.5.5` | `conda-forge` |
| `scipy` | `1.18.1` | `conda-forge` |
| `matplotlib` | `3.11.2` | `conda-forge` |
| `mpmath` | `1.4.1` | `conda-forge` |
| `gmpy2` | `2.3.2` (`GMP 6.3.0`, `MPFR 4.2.2`, `MPC 1.4.1`) | `conda-forge` |
| `pytest` | `9.2.0` | `conda-forge` |
| `mpmath` arithmetic backend | `gmpy` (`gmpy2 2.3.2`) | Native GMP/MPFR/MPC bignum backend active |
| BLAS / LAPACK | OpenBLAS `0.3.34` (`libopenblas`, pthreads) | `conda-forge` |

The Python version (`3.12.16`) matches the GitHub Actions CI runner, and all five `requirements.txt` packages match the versions recorded in the local scan and in CI above.

## Planned additions

`conda` (Miniforge3: `conda 26.11.0`, `mamba 2.10.0`, `/workspace/miniforge3`) and `gmpy2` (`2.3.2` with `GMP 6.3.0`, `MPFR 4.2.2`, `MPC 1.4.1`, switching `mpmath.libmp.BACKEND` to `gmpy`) have now been **provisioned locally** in the `embeddings` environment via [`environment.yml`](./environment.yml) (see [Conda baseline environment](#conda-baseline-environment-provisioned-december-27-2026)). The following component remains a **planned next addition** and is **not installed yet**:

| Component | Source | Purpose |
| --- | --- | --- |
| SageMath (`sage`) | `conda-forge` | Symbolic computer-algebra system planned for `bootstrap/environment/`; remains `pending Sage` (see [SageMath status](#sagemath-status-pending-sage)) |

`conda` (Miniforge3) remains the environment manager used to install these planned additions as prebuilt `conda-forge` binaries without manual source compilation.
