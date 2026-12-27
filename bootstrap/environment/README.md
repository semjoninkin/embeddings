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

- **Computer algebra & symbolic / JIT / acceleration:** `sage` (SageMath), `sympy`, `gmpy2`, `numba`, `cython`, `networkx`, `torch`, `jax`
- **Environment managers & containers:** `conda`, `mamba`, `docker`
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

## Planned additions

The following components are **not installed yet** and are planned to be provisioned here in `bootstrap/environment/` (documented only; no installation performed yet):

| Component | Source | Purpose |
| --- | --- | --- |
| `conda` | `conda-forge` | Environment manager for installing `gmpy2` and native system/mathematical libraries (GMP, MPFR, MPC, and future symbolic stacks) as prebuilt binaries without manual source compilation |
| `gmpy2` | `conda-forge` | Native GMP/MPFR/MPC bignum accelerator for `mpmath`, replacing the current pure-Python backend (`mpmath.libmp.BACKEND == "python"`) with compiled bignum operations for high-precision (50+ digit) computations |
