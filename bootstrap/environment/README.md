# Environment

Current runtime and validation environment specification for the bootstrap pipeline (`bootstrap/environment`). This document records the exact environment used by the automated validation layer (`bootstrap/validation`) and the local development machine as of December 27, 2026.

## CI validation environment (GitHub Actions)

Automated validation runs on GitHub-hosted runners via [`.github/workflows/validation.yml`](../../.github/workflows/validation.yml) (`Bootstrap Validation`, job `Bootstrap Tests (50-digit mpmath)`):

| Component | Setting / Version | Notes |
| --- | --- | --- |
| Runner | `ubuntu-latest` (GitHub-hosted) | Linux x86_64; runs on `push`, `pull_request`, and `workflow_dispatch` |
| Concurrency | `bootstrap-validation-${{ github.ref }}` | Cancels superseded in-progress runs on the same branch |
| Python | `3.12` | Provisioned via `actions/setup-python@v7` with `cache: "pip"` |
| Actions Node runtime | Node.js 24 | `actions/checkout@v7`, `actions/setup-python@v7`, `actions/upload-artifact@v7` (zero Node.js 20 deprecation warnings) |
| Dependencies | [`requirements.txt`](../../requirements.txt) | Installed via `python -m pip install -r requirements.txt` |
| Standalone checks | `kms_landau_check.py`, `euler_vs_virasoro_check.py` | Both scripts in [`bootstrap/validation/artifacts/`](../validation/artifacts/) are executed directly |
| Test suite | `pytest -v -rs --junitxml=bootstrap-junit.xml bootstrap/` | Auto-discovers all tests under `bootstrap/`; publishes a Markdown table to the GitHub Step Summary and uploads `bootstrap-junit-report` |

## Local development environment

Snapshot of the local machine used to run and verify scripts prior to CI:

| Component | Version |
| --- | --- |
| OS | Debian GNU/Linux 13 (`trixie`), Linux `6.12.115+` (`x86_64`) |
| Python | `3.13.5` |
| Node.js | `v24.22.3` |

## Python dependencies

Declared in the repository root [`requirements.txt`](../../requirements.txt) (unpinned package names; versions below were verified locally on December 27, 2026):

| Package | Verified local version | Role |
| --- | --- | --- |
| `numpy` | `2.5.5` | Array numerical computations (seed and bridge scripts) |
| `scipy` | `1.18.1` | Scientific routines and linear algebra |
| `matplotlib` | `3.11.2` | Diagnostic 2D plots and rainbow diagrams |
| `mpmath` | `1.4.1` | Arbitrary-precision arithmetic (50-digit validation checks at `mp.dps = 65`) |
| `pytest` | `9.2.0` | Automated test runner for `bootstrap/` |

## SageMath status (`pending Sage`)

- **Current state:** SageMath (`sage`) is **not installed** in the local environment or on the GitHub-hosted `ubuntu-latest` runner.
- **Stub test:** [`bootstrap/validation/tests/test_sage_pending.py`](../validation/tests/test_sage_pending.py) is intentionally kept as a `SKIPPED` test with reason `pending Sage`. It appears explicitly in `pytest -rs` output and in the GitHub Actions Step Summary without blocking the mandatory 50-digit `mpmath` validation suite.
- **Planned next step:** Provision a reproducible SageMath environment here in `bootstrap/environment/` (for local runs and CI) and replace the `pending Sage` stub with live symbolic checks (Dedekind eta quotient, exact `q`-expansion, and `SL(2, ℤ)` modular transformations).
