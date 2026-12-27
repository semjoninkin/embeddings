# Metal environment tests

Placeholder for tests specific to the Apple Silicon (macOS Metal / MPS) Conda environment `environment-metal` (declared in [`../environment.yml`](../environment.yml)).

The Metal variant is used **in addition to** the CPU base environment in [`../../environment/`](../../environment/). Metal-specific tests added here will run only on Apple Silicon Macs with native macOS Conda.

These tests are not part of the Linux CPU-only GitHub Actions CI (`Bootstrap Validation`), which runs only `bootstrap/environment/environment/tests` (14 tests) and `bootstrap/validation/tests` (6 tests).
