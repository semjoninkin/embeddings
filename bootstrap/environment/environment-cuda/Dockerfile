# CUDA computational environment built strictly from bootstrap/environment/environment-cuda/environment.yml
# (PyTorch 2.5.1 with pytorch-cuda=12.4 and cuDNN 9.1, JAX 0.4.35 with CUDA 12 jaxlib 0.4.34).
# Base image: official NVIDIA CUDA 12.4.1 runtime with cuDNN, matching pytorch-cuda=12.4.
# Build from the repository root:
#   docker build -f bootstrap/environment/environment-cuda/Dockerfile -t embeddings-env-cuda .
# Run on an NVIDIA GPU host with the NVIDIA Container Toolkit:
#   docker run --rm --gpus all embeddings-env-cuda
# Not built or run by GitHub Actions CI (CPU-only runners); CI builds bootstrap/environment/environment/Dockerfile.
FROM nvidia/cuda:12.4.1-cudnn-runtime-ubuntu22.04

LABEL org.opencontainers.image.title="embeddings (environment-cuda)" \
      org.opencontainers.image.description="Reproducible NVIDIA CUDA scientific environment (Python 3.12.16, PyTorch 2.5.1 CUDA 12.4, JAX 0.4.35 CUDA 12)" \
      org.opencontainers.image.licenses="CC0-1.0"

ENV DEBIAN_FRONTEND=noninteractive \
    MAMBA_ROOT_PREFIX=/opt/conda \
    ENV_NAME="environment-cuda" \
    CONDA_OVERRIDE_CUDA="12.4" \
    PYTHONUNBUFFERED=1 \
    MPLBACKEND=Agg

# 1. Install the native build toolchain and utilities needed by micromamba
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
      gcc \
      g++ \
      clang \
      gfortran \
      cmake \
      make \
      pkg-config \
      ninja-build \
      bzip2 \
      ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# 2. Install micromamba 2.10.0 (same toolchain version as the CPU image) and a non-root user
COPY --from=mambaorg/micromamba:2.10.0-debian13-slim /bin/micromamba /usr/local/bin/micromamba
ARG CONTAINER_WORKDIR=/workspace
ENV CONTAINER_WORKDIR=${CONTAINER_WORKDIR}

RUN groupadd --gid 1000 mambauser && \
    useradd --uid 1000 --gid 1000 --create-home --shell /bin/bash mambauser && \
    mkdir -p "${MAMBA_ROOT_PREFIX}" "${CONTAINER_WORKDIR}" && \
    chown -R mambauser:mambauser "${MAMBA_ROOT_PREFIX}" "${CONTAINER_WORKDIR}"

# 3. Create the environment-cuda Conda environment strictly from environment-cuda/environment.yml (cached layer)
USER mambauser
ARG BUILD_ENV_FILE=/tmp/environment-cuda.yml
COPY --chown=mambauser:mambauser bootstrap/environment/environment-cuda/environment.yml ${BUILD_ENV_FILE}
RUN micromamba create -y -f ${BUILD_ENV_FILE} && \
    micromamba clean --all --yes && \
    rm -f ${BUILD_ENV_FILE}

# 4. Verify pinned runtime invariants inside the image (no GPU required at build time)
RUN micromamba run -n environment-cuda python -c "\
import sys, torch, jax, jaxlib; \
assert sys.version.split()[0] == '3.12.16'; \
assert torch.__version__.startswith('2.5.1'); \
assert torch.version.cuda == '12.4'; \
assert jax.__version__ == '0.4.35'; \
print('Verified container runtime:', sys.version.split()[0], 'torch', torch.__version__, 'cuda', torch.version.cuda, 'jax', jax.__version__)"

# 5. Copy repository workspace
WORKDIR ${CONTAINER_WORKDIR}
COPY --chown=mambauser:mambauser . ./

# 6. Container healthcheck: Python version and torch/jax imports (does not require a GPU)
HEALTHCHECK --interval=30s --timeout=20s --start-period=10s --retries=3 \
    CMD micromamba run -n environment-cuda python -c "import sys, torch, jax; assert sys.version.split()[0] == '3.12.16'; assert torch.version.cuda == '12.4'"

# Default command reports Python, PyTorch, and JAX versions and CUDA availability
CMD ["micromamba", "run", "-n", "environment-cuda", "python", "-c", "import sys, torch, jax; print('Python', sys.version.split()[0]); print('PyTorch', torch.__version__, '| CUDA build', torch.version.cuda, '| torch.cuda.is_available():', torch.cuda.is_available()); print('JAX', jax.__version__, '| default backend:', jax.default_backend()); print('JAX devices:', jax.devices())"]
