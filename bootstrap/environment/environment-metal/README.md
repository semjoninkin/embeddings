# environment-metal (Apple Silicon / Metal)

Placeholder for the Apple Silicon target of the bootstrap environment: native macOS Conda on Apple Silicon, using the Metal / MPS GPU backends.

Linux Docker containers do not expose the Apple Metal GPU, so this variant targets a native macOS Conda setup ([`environment.yml`](./environment.yml), `name: environment-metal`) rather than a Docker image.

This variant is not used by GitHub Actions CI, which runs on Linux CPU-only runners with [`../environment/environment.yml`](../environment/environment.yml). Metal-specific tests will live in [`tests/`](./tests/).
