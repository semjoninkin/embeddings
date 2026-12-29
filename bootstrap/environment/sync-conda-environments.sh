#!/usr/bin/env bash
# Synchronize local Conda environment names with the `name:` fields declared
# in bootstrap/environment/*/environment.yml.
#
# Defaults to dry-run mode (no changes made). Pass --apply to execute
# `conda rename` for any detected previous environment names.
# This script never deletes or recreates environments.
#
# Optional environments (`environment-cuda`, `environment-metal`) that are not
# installed locally are reported as skipped instead of failing, so the script
# exits 0 on hosts and CI runners where they are absent.

set -euo pipefail

APPLY=0

usage() {
  cat <<'USAGE'
Usage: bootstrap/environment/sync-conda-environments.sh [--apply] [-h|--help]

Synchronize local Conda environment names against bootstrap/environment/*/environment.yml.
By default runs in dry-run mode and only reports planned renames and missing
environments.

Options:
  --apply     Execute `conda rename` for environments found under previous names.
  -h, --help  Show this help message and exit.

Environment variables:
  MINIFORGE_ROOT Optional path to the Miniforge installation (default: miniforge3 next to the repository).
  CONDA_BIN   Optional path to the `conda` executable (auto-detected if unset).
USAGE
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --apply)
      APPLY=1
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
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
ENV_DIR="${SCRIPT_DIR}"
MINIFORGE_DIR="${MINIFORGE_ROOT:-$REPO_ROOT/../miniforge3}"

if [ ! -d "${ENV_DIR}" ]; then
  printf 'Error: environment directory not found: %s\n' "${ENV_DIR}" >&2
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
    "${HOME}/miniforge3/bin/conda" \
    "${HOME}/mambaforge/bin/conda" \
    "${HOME}/miniconda3/bin/conda" \
    "${HOME}/anaconda3/bin/conda" \
    "${MINIFORGE_DIR}/bin/conda"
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

CONDA_CMD="$(find_conda || true)"
if [ -z "${CONDA_CMD}" ]; then
  printf 'Error: conda executable not found in PATH or standard locations (set CONDA_BIN).\n' >&2
  exit 1
fi

# Extract top-level `name:` value from a Conda environment YAML file (POSIX awk).
read_yaml_name() {
  awk '
    /^[[:space:]]*name[[:space:]]*:/ {
      val = $0
      sub(/^[[:space:]]*name[[:space:]]*:[[:space:]]*/, "", val)
      sub(/[[:space:]]*#.*$/, "", val)
      sub(/[[:space:]]+$/, "", val)
      if ((substr(val, 1, 1) == "\"" && substr(val, length(val), 1) == "\"") ||
          (substr(val, 1, 1) == "\047" && substr(val, length(val), 1) == "\047")) {
        val = substr(val, 2, length(val) - 2)
      }
      print val
      exit
    }
  ' "$1"
}

# Collect all YAML files under bootstrap/environment/ in deterministic order.
YAML_FILES=()
while IFS= read -r f; do
  [ -n "${f}" ] && YAML_FILES+=("${f}")
done < <(find "${ENV_DIR}" -maxdepth 2 -type f \( -name '*.yml' -o -name '*.yaml' \) | LC_ALL=C sort)

if [ "${#YAML_FILES[@]}" -eq 0 ]; then
  printf 'No YAML files found in %s\n' "${ENV_DIR}"
  exit 0
fi

# Collect all target names declared across YAML files to avoid accidental collisions.
TARGET_NAMES=()
for yml in "${YAML_FILES[@]}"; do
  tname="$(read_yaml_name "${yml}")"
  if [ -n "${tname}" ]; then
    TARGET_NAMES+=("${tname}")
  fi
done

# Parse existing named local Conda environments from `conda env list`.
list_local_envs() {
  "${CONDA_CMD}" env list | awk '
    /^[[:space:]]*#/ || /^[[:space:]]*$/ { next }
    {
      name = $1
      if (name != "" && substr(name, 1, 1) != "/" && name != "*" && name != "+") {
        print name
      }
    }
  '
}

LOCAL_ENVS=()
while IFS= read -r ename; do
  [ -n "${ename}" ] && LOCAL_ENVS+=("${ename}")
done < <(list_local_envs)

in_list() {
  local needle="$1"
  shift
  local item
  for item in "$@"; do
    if [ "${item}" = "${needle}" ]; then
      return 0
    fi
  done
  return 1
}

# Optional environments may legitimately be absent (for example on CPU-only
# hosts and in GitHub Actions CI); a missing optional environment is skipped.
is_optional_env() {
  case "$1" in
    environment-cuda|environment-metal) return 0 ;;
    *) return 1 ;;
  esac
}

# Return candidate previous local names for a given YAML target name.
previous_candidates_for() {
  local target="$1"
  case "${target}" in
    environment)
      printf '%s\n' "embeddings-default" "embeddings"
      ;;
    environment-cuda)
      printf '%s\n' "cuda-embeddings" "embeddings-cuda"
      ;;
    environment-*)
      local suffix="${target#environment-}"
      printf '%s\n' "embeddings-${suffix}" "${suffix}-embeddings"
      ;;
  esac
}

if [ "${APPLY}" -eq 1 ]; then
  MODE_LABEL="APPLY"
else
  MODE_LABEL="DRY-RUN"
fi

printf 'Conda environment name sync (%s)\n' "${MODE_LABEL}"
printf 'Conda binary: %s\n' "${CONDA_CMD}"
printf 'YAML directory: %s\n\n' "${ENV_DIR#"${REPO_ROOT}/"}"

COUNT_OK=0
COUNT_RENAME=0
COUNT_RENAMED=0
COUNT_MISSING=0
COUNT_OPTIONAL_MISSING=0
COUNT_INVALID=0
PENDING_RENAME_TARGETS=()

for yml in "${YAML_FILES[@]}"; do
  rel_path="${yml#"${REPO_ROOT}/"}"
  target_name="$(read_yaml_name "${yml}")"

  if [ -z "${target_name}" ]; then
    printf '[SKIP]    %s -> missing `name:` field\n' "${rel_path}"
    COUNT_INVALID=$((COUNT_INVALID + 1))
    continue
  fi

  if [ "${#LOCAL_ENVS[@]}" -gt 0 ] && in_list "${target_name}" "${LOCAL_ENVS[@]}"; then
    printf '[OK]      %s -> %s (local environment exists)\n' "${rel_path}" "${target_name}"
    COUNT_OK=$((COUNT_OK + 1))
    continue
  fi

  matched_previous=""
  while IFS= read -r cand; do
    [ -z "${cand}" ] && continue
    [ "${cand}" = "base" ] && continue
    if [ "${#TARGET_NAMES[@]}" -gt 0 ] && in_list "${cand}" "${TARGET_NAMES[@]}"; then
      continue
    fi
    if [ "${#LOCAL_ENVS[@]}" -gt 0 ] && in_list "${cand}" "${LOCAL_ENVS[@]}"; then
      matched_previous="${cand}"
      break
    fi
  done < <(previous_candidates_for "${target_name}")

  if [ -n "${matched_previous}" ]; then
    if [ "${APPLY}" -eq 1 ]; then
      printf '[RENAME]  %s -> renaming local environment `%s` to `%s`...\n' \
        "${rel_path}" "${matched_previous}" "${target_name}"
      "${CONDA_CMD}" rename -n "${matched_previous}" "${target_name}"
      printf '          done: `%s` -> `%s`\n' "${matched_previous}" "${target_name}"
      COUNT_RENAMED=$((COUNT_RENAMED + 1))
    else
      printf '[RENAME]  %s -> local `%s` should be renamed to `%s` (dry-run)\n' \
        "${rel_path}" "${matched_previous}" "${target_name}"
      printf '          planned: %s rename -n %s %s\n' \
        "${CONDA_CMD}" "${matched_previous}" "${target_name}"
      COUNT_RENAME=$((COUNT_RENAME + 1))
      PENDING_RENAME_TARGETS+=("${target_name}")
    fi
  elif is_optional_env "${target_name}"; then
    printf '[SKIP]    %s -> optional `%s` not found locally\n' "${rel_path}" "${target_name}"
    printf '          optional; create when needed with: conda env create -f %s\n' "${rel_path}"
    COUNT_OPTIONAL_MISSING=$((COUNT_OPTIONAL_MISSING + 1))
  else
    printf '[MISSING] %s -> `%s` not found locally\n' "${rel_path}" "${target_name}"
    printf '          create with: conda env create -f %s\n' "${rel_path}"
    COUNT_MISSING=$((COUNT_MISSING + 1))
  fi
done

printf '\nSummary (%s):\n' "${MODE_LABEL}"
printf '  Matched (OK):    %d\n' "${COUNT_OK}"
if [ "${APPLY}" -eq 1 ]; then
  printf '  Renamed:         %d\n' "${COUNT_RENAMED}"
else
  printf '  Pending rename:  %d\n' "${COUNT_RENAME}"
fi
printf '  Missing:         %d\n' "${COUNT_MISSING}"
if [ "${COUNT_OPTIONAL_MISSING}" -gt 0 ]; then
  printf '  Optional absent: %d\n' "${COUNT_OPTIONAL_MISSING}"
fi
if [ "${COUNT_INVALID}" -gt 0 ]; then
  printf '  Skipped invalid: %d\n' "${COUNT_INVALID}"
fi

if [ "${APPLY}" -eq 0 ] && [ "${COUNT_RENAME}" -gt 0 ]; then
  printf '\nNo changes were made (dry-run). Re-run with --apply to rename.\n'
fi

# Smoke test: verify each YAML target name exists in `conda env list` and Python responds.
printf '\n=== Environment smoke test ===\n'
CURRENT_ENVS=()
while IFS= read -r ename; do
  [ -n "${ename}" ] && CURRENT_ENVS+=("${ename}")
done < <(list_local_envs)

SMOKE_OK=0
SMOKE_SKIP=0
SMOKE_FAIL=0

for yml in "${YAML_FILES[@]}"; do
  target_name="$(read_yaml_name "${yml}")"
  [ -z "${target_name}" ] && continue

  if [ "${#CURRENT_ENVS[@]}" -gt 0 ] && in_list "${target_name}" "${CURRENT_ENVS[@]}"; then
    if smoke_out="$("${CONDA_CMD}" run -n "${target_name}" python -c 'import sys, mpmath; py=sys.version.split()[0]; be=mpmath.libmp.BACKEND; assert py == "3.12.16", f"expected Python 3.12.16, got {py}"; assert be == "gmpy", f"expected mpmath backend gmpy, got {be}"; print(f"Python {py} (mpmath backend={be})")' 2>&1)"; then
      smoke_line="$(printf '%s\n' "${smoke_out}" | tail -n 1)"
      printf '[OK]   %-22s %s\n' "${target_name}" "${smoke_line}"
      SMOKE_OK=$((SMOKE_OK + 1))
    else
      rc=$?
      smoke_err="$(printf '%s\n' "${smoke_out}" | tail -n 1)"
      printf '[FAIL] %-22s %s (exit %d)\n' "${target_name}" "${smoke_err}" "${rc}"
      SMOKE_FAIL=$((SMOKE_FAIL + 1))
    fi
  elif [ "${APPLY}" -eq 0 ] && [ "${#PENDING_RENAME_TARGETS[@]}" -gt 0 ] && in_list "${target_name}" "${PENDING_RENAME_TARGETS[@]}"; then
    printf '[SKIP] %-22s pending rename (dry-run; re-run with --apply to verify)\n' "${target_name}"
    SMOKE_SKIP=$((SMOKE_SKIP + 1))
  elif is_optional_env "${target_name}"; then
    printf '[SKIP] %-22s optional environment not installed locally\n' "${target_name}"
    SMOKE_SKIP=$((SMOKE_SKIP + 1))
  else
    printf '[FAIL] %-22s not found in `conda env list`\n' "${target_name}"
    SMOKE_FAIL=$((SMOKE_FAIL + 1))
  fi
done

if [ "${SMOKE_FAIL}" -gt 0 ]; then
  printf '\nSmoke test failed: %d passed, %d skipped, %d failed.\n'     "${SMOKE_OK}" "${SMOKE_SKIP}" "${SMOKE_FAIL}" >&2
  exit 1
fi

printf '\nSmoke test passed: %d verified, %d skipped, 0 failed.\n'   "${SMOKE_OK}" "${SMOKE_SKIP}"
