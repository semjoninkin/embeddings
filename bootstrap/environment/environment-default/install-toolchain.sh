#!/usr/bin/env bash
# Install native C/C++/Fortran/CMake/Ninja build toolchain on Debian hosts.
#
# Usage:
#   ./bootstrap/environment/environment-default/install-toolchain.sh --dry-run   # Preview only
#   ./bootstrap/environment/environment-default/install-toolchain.sh             # Install via sudo apt-get

set -euo pipefail

DRY_RUN=0

usage() {
  cat <<'USAGE'
Usage: bootstrap/environment/environment-default/install-toolchain.sh [--dry-run] [-h|--help]

Install the native system build toolchain via apt on Debian:
  gcc, g++, clang, gfortran, cmake, make, pkg-config, ninja-build

Options:
  --dry-run   Show which packages would be installed without modifying the system.
  -h, --help  Show this help message and exit.
USAGE
}

while [ "$#" -gt 0 ]; do
  case "$1" in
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

# 1. Verify host OS is Debian via /etc/os-release
if [ ! -r /etc/os-release ]; then
  printf 'Error: /etc/os-release not found; this script supports Debian only.\n' >&2
  exit 1
fi

OS_ID="$(awk -F= '$1 == "ID" { gsub(/"/, "", $2); print tolower($2); exit }' /etc/os-release)"
OS_PRETTY="$(awk -F= '$1 == "PRETTY_NAME" { gsub(/"/, "", $2); print $2; exit }' /etc/os-release)"

if [ "${OS_ID}" != "debian" ]; then
  printf 'Error: unsupported OS (%s, ID=%s). This script requires Debian.\n' \
    "${OS_PRETTY:-unknown}" "${OS_ID:-unknown}" >&2
  exit 1
fi

PACKAGES=(
  gcc
  g++
  clang
  gfortran
  cmake
  make
  pkg-config
  ninja-build
)

TOOLS=(
  gcc
  g++
  clang
  gfortran
  cmake
  make
  pkg-config
  ninja
)

printf 'Host OS: %s (ID=%s)\n' "${OS_PRETTY:-Debian}" "${OS_ID}"

if [ "${DRY_RUN}" -eq 1 ]; then
  printf 'Mode: DRY-RUN (no system changes will be made)\n\n'
  printf 'Target apt packages:\n'
  for pkg in "${PACKAGES[@]}"; do
    if dpkg-query -W -f='${Status}\n' "${pkg}" 2>/dev/null | grep -q '^install ok installed$'; then
      printf '  [INSTALLED] %s\n' "${pkg}"
    else
      printf '  [WOULD INSTALL] %s\n' "${pkg}"
    fi
  done
  printf '\nPlanned commands:\n'
  printf '  sudo apt-get update\n'
  printf '  sudo apt-get install -y %s\n' "${PACKAGES[*]}"
  printf '\nNo changes were made (--dry-run). Re-run without --dry-run to install.\n'
  exit 0
fi

# 2. Install packages via sudo apt-get install -y
printf 'Mode: INSTALL\n'
sudo apt-get update
sudo apt-get install -y "${PACKAGES[@]}"

# 3. Smoke test: check --version and exit code for every utility
printf '\n=== Toolchain smoke test ===\n'
FAILURES=0
for tool in "${TOOLS[@]}"; do
  if ! command -v "${tool}" >/dev/null 2>&1; then
    printf '[FAIL] %-12s not found in PATH\n' "${tool}"
    FAILURES=$((FAILURES + 1))
    continue
  fi
  if version_line="$("${tool}" --version 2>&1 | head -n 1)"; then
    printf '[OK]   %-12s %s\n' "${tool}" "${version_line}"
  else
    rc=$?
    printf '[FAIL] %-12s --version exited with code %d\n' "${tool}" "${rc}"
    FAILURES=$((FAILURES + 1))
  fi
done

if [ "${FAILURES}" -gt 0 ]; then
  printf '\nSmoke test failed: %d tool(s) reported errors.\n' "${FAILURES}" >&2
  exit 1
fi

printf '\nSmoke test passed: all %d tools verified.\n' "${#TOOLS[@]}"
