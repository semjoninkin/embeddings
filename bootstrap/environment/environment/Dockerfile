# CPU computational environment built strictly from bootstrap/environment/environment/environment.yml
# Base OS matches the local Debian 13 (trixie) host and mamba 2.10.0 toolchain.
FROM mambaorg/micromamba:2.10.0-debian13-slim

LABEL org.opencontainers.image.title="embeddings (environment)" \
      org.opencontainers.image.description="Reproducible CPU scientific environment (Python 3.12.16, mpmath/gmpy2, SageMath 10.10)" \
      org.opencontainers.image.licenses="CC0-1.0"

ENV DEBIAN_FRONTEND=noninteractive \
    ENV_NAME="environment" \
    PYTHONUNBUFFERED=1 \
    MPLBACKEND=Agg

# 1. Install the same native C/C++/Fortran/CMake/Ninja build toolchain as install-toolchain.sh
USER root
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
      ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# 2. Rename the default micromamba account to a neutral name
#    (supported method from the micromamba-docker documentation; user and group ids unchanged)
ARG NEW_MAMBA_USER=mamba
RUN usermod "--login=${NEW_MAMBA_USER}" "--home=/home/${NEW_MAMBA_USER}" --move-home "${MAMBA_USER}" && \
    groupmod "--new-name=${NEW_MAMBA_USER}" "${MAMBA_USER}" && \
    echo "${NEW_MAMBA_USER}" > /etc/arg_mamba_user
ENV MAMBA_USER=${NEW_MAMBA_USER}

# 3. Create Conda environment strictly from environment/environment.yml (cached layer)
USER $MAMBA_USER
ARG BUILD_ENV_FILE=/tmp/environment.yml
COPY --chown=$MAMBA_USER:$MAMBA_USER bootstrap/environment/environment/environment.yml ${BUILD_ENV_FILE}
RUN micromamba create -y -f ${BUILD_ENV_FILE} && \
    micromamba clean --all --yes && \
    rm -f ${BUILD_ENV_FILE}

# 4. Verify pinned runtime invariants inside the image
RUN micromamba run -n environment python -c "\
import sys, PIL, mpmath, sage.version; \
assert sys.version.split()[0] == '3.12.16'; \
assert mpmath.libmp.BACKEND == 'gmpy'; \
assert PIL.__version__ == '12.3.0'; \
assert sage.version.version == '10.10'; \
print('Verified container runtime:', sys.version.split()[0], mpmath.libmp.BACKEND, PIL.__version__, sage.version.version)"

# 5. Copy repository workspace
ARG CONTAINER_WORKDIR=/workspace
ENV CONTAINER_WORKDIR=${CONTAINER_WORKDIR}

WORKDIR ${CONTAINER_WORKDIR}
COPY --chown=$MAMBA_USER:$MAMBA_USER . ./

# 6. Container healthcheck (foundation for blue-green deployment)
HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD micromamba run -n environment python -c "import mpmath, sage.version; assert mpmath.libmp.BACKEND == 'gmpy'; assert sage.version.version.startswith('10.')"

# Default command runs the full 20-test bootstrap suite
CMD ["pytest", "-v", "-rs", "bootstrap/environment/environment/tests", "bootstrap/validation/tests"]
