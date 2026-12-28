# CUDA environment tests

Placeholder for tests specific to the NVIDIA CUDA environment `environment-cuda` (declared in [`../environment.yml`](../environment.yml), container image in [`../Dockerfile`](../Dockerfile)).

The CUDA variant is used **in addition to** the CPU base environment in [`../../environment/`](../../environment/). CUDA-specific tests added here will run only on NVIDIA GPU hosts or inside the CUDA container started with `--gpus all`.

These tests are intentionally excluded from the CPU-only GitHub Actions CI (`Bootstrap Validation`), which runs only `bootstrap/environment/environment/tests` (14 tests) and `bootstrap/validation/tests` (6 tests).
