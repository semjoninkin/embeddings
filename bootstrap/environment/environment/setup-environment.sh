#!/usr/bin/env bash
# Single-command local setup and verification for a Conda environment declared
# under bootstrap/environment/<folder>/environment.yml (default: the Conda
# environment `environment`, declared in bootstrap/environment/environment/environment.yml).
#
# Usage:
#   bash bootstrap/environment/environment/setup-environment.sh [options]
#
# Options:
#   --env <name>   Conda environment name to create or update from
#                  bootstrap/environment/<name>/environment.yml (default: environment)
#   --recreate     Remove any existing environment with that name and recreate
#                  it cleanly from YAML (recommended after pin or solver changes)
#   --skip-tests   Skip standalone validation scripts and pytest
#   --dry-run      Print the planned steps without modifying any environment
#   -h, --help     Show this help message and exit

set -euo pipefail

ENV_NAME="environment"
RECREATE=0
SKIP_TESTS=0
DRY_RUN=0

usage() {
  cat <<'USAGE'
Usage: bootstrap/environment/environment/setup-environment.sh [options]

Single-command local setup and verification for a Conda environment declared
in bootstrap/environment/<name>/environment.yml.

Options:
  --env <name>   Environment name (default: environment)
  --recreate     Remove existing environment and create cleanly from YAML
  --skip-tests   Skip standalone validation scripts and pytest
  --dry-run      Print planned steps without making changes
  -h, --help     Show this help message and exit

Environment variables:
  MAMBA_BIN      Optional path to mamba or micromamba executable
  CONDA_BIN      Optional path to conda executable
  MINIFORGE_ROOT Optional path to the Miniforge installation (default: miniforge3 next to the repository)
USAGE
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --env)
      if [ "$#" -lt 2 ]; then
        printf 'Error: --env requires an argument.\n' >&2
        exit 2
      fi
      ENV_NAME="$2"
      shift
      ;;
    --recreate)
      RECREATE=1
      ;;
    --skip-tests)
      SKIP_TESTS=1
      ;;
    --dry-run)
      DRY_RUN=1
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      printf 'Error: unknown option: %s\n' "$1" >&2
      usage >&2
      exit 2
      ;;
  esac
  shift
done

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ENV_BASE_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../../.." && pwd)"
YAML_FILE="${ENV_BASE_DIR}/${ENV_NAME}/environment.yml"
MINIFORGE_DIR="${MINIFORGE_ROOT:-$REPO_ROOT/../miniforge3}"

if [ ! -f "${YAML_FILE}" ]; then
  printf 'Error: environment YAML not found: %s\n' "${YAML_FILE}" >&2
  exit 1
fi

# Look for a Conda tool in locations provided by the active Conda environment.
find_in_conda_environment() {
  local root
  local -a roots=()
  if [ -n "${CONDA_PREFIX:-}" ]; then
    roots+=("${CONDA_PREFIX}" "${CONDA_PREFIX}/../..")
  fi
  if [ -n "${CONDA_EXE:-}" ]; then
    roots+=("$(dirname "$(dirname "${CONDA_EXE}")")")
  fi
  if [ -n "${MAMBA_ROOT_PREFIX:-}" ]; then
    roots+=("${MAMBA_ROOT_PREFIX}")
  fi
  for root in "${roots[@]}"; do
    if [ -x "${root}/bin/${1}" ]; then
      root="$(cd "${root}" && pwd)"
      printf '%s\n' "${root}/bin/${1}"
      return 0
    fi
  done
  return 1
}

find_manager() {
  for var_cmd in "${MAMBA_BIN:-}" "${CONDA_BIN:-}" "${MAMBA_EXE:-}"; do
    if [ -n "${var_cmd}" ] && [ -x "${var_cmd}" ]; then
      printf '%s\n' "${var_cmd}"
      return 0
    fi
  done
  for cmd in mamba conda micromamba; do
    if command -v "${cmd}" >/dev/null 2>&1; then
      command -v "${cmd}"
      return 0
    fi
  done
  for candidate in \
    "${MINIFORGE_DIR}/bin/mamba" \
    "${MINIFORGE_DIR}/bin/conda" \
    "${HOME}/miniforge3/bin/mamba" \
    "${HOME}/miniforge3/bin/conda" \
    "${HOME}/mambaforge/bin/mamba" \
    "${HOME}/miniconda3/bin/conda"
  do
    if [ -x "${candidate}" ]; then
      printf '%s\n' "${candidate}"
      return 0
    fi
  done
  for local_tool in mamba conda; do
    if find_in_conda_environment "${local_tool}"; then
      return 0
    fi
  done
  return 1
}

find_conda() {
  if [ -n "${CONDA_BIN:-}" ] && [ -x "${CONDA_BIN}" ]; then
    printf '%s\n' "${CONDA_BIN}"
    return 0
  fi
  if command -v conda >/dev/null 2>&1; then
    command -v conda
    return 0
  fi
  for candidate in \
    "${MINIFORGE_DIR}/bin/conda" \
    "${HOME}/miniforge3/bin/conda" \
    "${HOME}/mambaforge/bin/conda" \
    "${HOME}/miniconda3/bin/conda"
  do
    if [ -x "${candidate}" ]; then
      printf '%s\n' "${candidate}"
      return 0
    fi
  done
  if find_in_conda_environment conda; then
    return 0
  fi
  return 1
}

PKG_MGR="$(find_manager || true)"
if [ -z "${PKG_MGR}" ]; then
  printf 'Error: no mamba, conda, or micromamba executable found (set MAMBA_BIN or CONDA_BIN).\n' >&2
  exit 1
fi

CONDA_CMD="$(find_conda || true)"
if [ -z "${CONDA_CMD}" ]; then
  CONDA_CMD="${PKG_MGR}"
fi

env_exists() {
  "${PKG_MGR}" env list | awk -v target="${ENV_NAME}" '
    /^[[:space:]]*#/ || /^[[:space:]]*$/ { next }
    $1 == target { found = 1 }
    END { exit(found ? 0 : 1) }
  '
}

env_prefix() {
  "${PKG_MGR}" env list | awk -v target="${ENV_NAME}" '
    /^[[:space:]]*#/ || /^[[:space:]]*$/ { next }
    $1 == target { print $NF; exit }
  '
}

printf '=== Setup Environment (%s) ===\n' "$([ "${DRY_RUN}" -eq 1 ] && printf 'DRY-RUN' || printf 'APPLY')"
printf 'Repository root: %s\n' "${REPO_ROOT}"
printf 'Environment:     %s\n' "${ENV_NAME}"
printf 'YAML file:       %s\n' "${YAML_FILE#"${REPO_ROOT}/"}"
printf 'Package manager: %s\n' "${PKG_MGR}"
printf 'Recreate mode:   %s\n' "$([ "${RECREATE}" -eq 1 ] && printf 'yes' || printf 'no')"
printf 'Run tests:       %s\n\n' "$([ "${SKIP_TESTS}" -eq 1 ] && printf 'no' || printf 'yes')"

if [ "${DRY_RUN}" -eq 1 ]; then
  step=1
  if [ "${RECREATE}" -eq 1 ]; then
    printf '[PLAN] %d. Remove existing environment (if present): %s env remove -n %s -y\n' "${step}" "${PKG_MGR}" "${ENV_NAME}"
    step=$((step + 1))
    printf '[PLAN] %d. Create fresh environment from YAML:       %s env create -f %s -y\n' "${step}" "${PKG_MGR}" "${YAML_FILE#"${REPO_ROOT}/"}"
  else
    printf '[PLAN] %d. Create or update environment from YAML:   %s env create/update -n %s -f %s\n' "${step}" "${PKG_MGR}" "${ENV_NAME}" "${YAML_FILE#"${REPO_ROOT}/"}"
  fi
  step=$((step + 1))
  printf '[PLAN] %d. Run sync-conda-environments.sh (read-only check and smoke test)\n' "${step}"
  step=$((step + 1))
  printf '[PLAN] %d. Run install-gpu-tools.sh (exits 0 on CPU-only hosts)\n' "${step}"
  step=$((step + 1))
  printf '[PLAN] %d. Verify Python 3.12.16, mpmath gmpy backend' "${step}"
  if [ "${ENV_NAME}" = "environment" ]; then
    printf ', Pillow 12.3.0, and SageMath 10.10\n'
  else
    printf '\n'
  fi
  if [ "${SKIP_TESTS}" -eq 0 ] && [ "${ENV_NAME}" = "environment" ]; then
    step=$((step + 1))
    printf '[PLAN] %d. Run standalone validation scripts and pytest -v -rs bootstrap/environment/environment/tests bootstrap/validation/tests\n' "${step}"
  fi
  step=$((step + 1))
  printf '[PLAN] %d. Report environment disk footprint (du -sh)\n' "${step}"
  printf '\nDry-run complete. No changes were made.\n'
  exit 0
fi

if [ "${RECREATE}" -eq 1 ]; then
  if env_exists; then
    printf '=== Step 1: Removing existing environment `%s` ===\n' "${ENV_NAME}"
    "${PKG_MGR}" env remove -n "${ENV_NAME}" -y
  else
    printf '=== Step 1: Environment `%s` does not exist yet (skipping remove) ===\n' "${ENV_NAME}"
  fi
  printf '\n=== Step 2: Creating fresh `%s` from YAML ===\n' "${ENV_NAME}"
  "${PKG_MGR}" env create -f "${YAML_FILE}" -y
else
  if env_exists; then
    printf '=== Step 1: Updating existing `%s` from YAML ===\n' "${ENV_NAME}"
    "${PKG_MGR}" env update -n "${ENV_NAME}" -f "${YAML_FILE}" --prune -y
  else
    printf '=== Step 1: Creating `%s` from YAML ===\n' "${ENV_NAME}"
    "${PKG_MGR}" env create -f "${YAML_FILE}" -y
  fi
fi

printf '\n=== Step 3: Checking environment names and smoke test ===\n'
CONDA_BIN="${CONDA_CMD}" bash "${SCRIPT_DIR}/../sync-conda-environments.sh"

printf '\n=== Step 4: Checking optional GPU tools ===\n'
bash "${SCRIPT_DIR}/../environment-cuda/install-gpu-tools.sh"

printf '\n=== Step 5: Verifying runtime packages in `%s` ===\n' "${ENV_NAME}"
if [ "${ENV_NAME}" = "environment" ]; then
  "${CONDA_CMD}" run -n "${ENV_NAME}" sage --version
  "${CONDA_CMD}" run -n "${ENV_NAME}" python -c '
import sys
import PIL
import mpmath
import sage.all
import sage.version

py_ver = sys.version.split()[0]
pil_ver = PIL.__version__
mp_backend = mpmath.libmp.BACKEND
sage_ver = sage.version.version

assert py_ver == "3.12.16", f"Expected Python 3.12.16, got {py_ver}"
assert mp_backend == "gmpy", f"Expected mpmath gmpy backend, got {mp_backend}"
assert pil_ver == "12.3.0", f"Expected Pillow 12.3.0, got {pil_ver}"
assert sage_ver == "10.10", f"Expected SageMath 10.10, got {sage_ver}"

print(f"[OK] Python {py_ver} | mpmath {mpmath.__version__} ({mp_backend}) | Pillow {pil_ver} | SageMath {sage_ver}")
'
else
  "${CONDA_CMD}" run -n "${ENV_NAME}" python -c '
import sys
import mpmath

py_ver = sys.version.split()[0]
mp_backend = mpmath.libmp.BACKEND

assert py_ver == "3.12.16", f"Expected Python 3.12.16, got {py_ver}"
assert mp_backend == "gmpy", f"Expected mpmath gmpy backend, got {mp_backend}"
print(f"[OK] Python {py_ver} | mpmath {mpmath.__version__} ({mp_backend})")
'
fi

if [ "${SKIP_TESTS}" -eq 0 ] && [ "${ENV_NAME}" = "environment" ]; then
  printf '\n=== Step 6: Running standalone validation scripts and pytest ===\n'
  (
    cd "${REPO_ROOT}"
    "${CONDA_CMD}" run -n "${ENV_NAME}" python bootstrap/validation/artifacts/kms_landau_check.py > /dev/null
    "${CONDA_CMD}" run -n "${ENV_NAME}" python bootstrap/validation/artifacts/euler_vs_virasoro_check.py > /dev/null
    "${CONDA_CMD}" run -n "${ENV_NAME}" pytest -v -rs bootstrap/environment/environment/tests bootstrap/validation/tests
  )
fi

PREFIX_PATH="$(env_prefix || true)"
if [ -n "${PREFIX_PATH}" ] && [ -d "${PREFIX_PATH}" ]; then
  printf '\n=== Step 7: Disk footprint ===\n'
  du -sh "${PREFIX_PATH}"
fi

printf '\nSetup and verification completed successfully for `%s`.\n' "${ENV_NAME}"
