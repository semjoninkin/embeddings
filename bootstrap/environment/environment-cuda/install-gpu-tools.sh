#!/usr/bin/env bash
# Optional manual installer for NVIDIA GPU utilities (nvidia-smi) on Debian hosts.
# Not called by install-toolchain.sh or sync-conda-environments.sh; exits 0 on CPU-only hosts (safe in CI).
#
# Usage:
#   ./bootstrap/environment/environment-cuda/install-gpu-tools.sh --dry-run   # Preview only
#   ./bootstrap/environment/environment-cuda/install-gpu-tools.sh             # Install nvidia-smi if an NVIDIA GPU is present

set -euo pipefail

DRY_RUN=0
PACKAGE="nvidia-smi"

usage() {
  cat <<'USAGE'
Usage: bootstrap/environment/environment-cuda/install-gpu-tools.sh [--dry-run] [-h|--help]

Optional manual step for Debian hosts with an NVIDIA GPU:
  - Detects an NVIDIA GPU via nvidia-smi (if installed) or lspci | grep -i nvidia
    (falling back to PCI vendor ID 0x10de under /sys/bus/pci/devices if lspci is absent).
  - Exits 0 without installing anything if no NVIDIA GPU is detected.
  - Otherwise installs nvidia-smi via sudo apt-get install -y nvidia-smi (requires
    Debian non-free repositories enabled) and runs an nvidia-smi smoke test.

Options:
  --dry-run   Show what would be done without modifying the system.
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

# 1. Detect NVIDIA GPU
GPU_DETECTED=0
DETECTION_METHOD=""

if command -v nvidia-smi >/dev/null 2>&1; then
  if nvidia-smi -L >/dev/null 2>&1; then
    GPU_DETECTED=1
    DETECTION_METHOD="nvidia-smi"
  fi
fi

if [ "${GPU_DETECTED}" -eq 0 ] && command -v lspci >/dev/null 2>&1; then
  if lspci | grep -qi nvidia; then
    GPU_DETECTED=1
    DETECTION_METHOD="lspci"
  fi
fi

if [ "${GPU_DETECTED}" -eq 0 ] && [ -d /sys/bus/pci/devices ]; then
  if grep -qi '^0x10de$' /sys/bus/pci/devices/*/vendor 2>/dev/null; then
    GPU_DETECTED=1
    DETECTION_METHOD="/sys/bus/pci/devices (vendor 0x10de)"
  fi
fi

if [ "${GPU_DETECTED}" -eq 0 ]; then
  printf 'No NVIDIA GPU detected on this host. Skipping GPU tools installation (exit 0).\n'
  exit 0
fi

printf 'NVIDIA GPU detected via %s.\n' "${DETECTION_METHOD}"

# 2. Verify host OS is Debian via /etc/os-release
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

printf 'Host OS: %s (ID=%s)\n' "${OS_PRETTY:-Debian}" "${OS_ID}"

if [ "${DRY_RUN}" -eq 1 ]; then
  printf 'Mode: DRY-RUN (no system changes will be made)\n\n'
  if dpkg-query -W -f='${Status}\n' "${PACKAGE}" 2>/dev/null | grep -q '^install ok installed$'; then
    printf 'Target apt package:\n  [INSTALLED] %s\n' "${PACKAGE}"
  else
    printf 'Target apt package:\n  [WOULD INSTALL] %s\n' "${PACKAGE}"
  fi
  printf '\nPlanned commands:\n'
  printf '  sudo apt-get update\n'
  printf '  sudo apt-get install -y %s\n' "${PACKAGE}"
  printf '  nvidia-smi\n'
  printf '\nNo changes were made (--dry-run). Re-run without --dry-run to install.\n'
  exit 0
fi

# 3. Install nvidia-smi via sudo apt-get install -y
printf 'Mode: INSTALL\n'
sudo apt-get update
sudo apt-get install -y "${PACKAGE}"

# 4. Smoke test: run nvidia-smi if installed
printf '\n=== GPU tools smoke test ===\n'
if ! command -v nvidia-smi >/dev/null 2>&1; then
  printf '[FAIL] nvidia-smi not found in PATH after installation.\n' >&2
  exit 1
fi

if nvidia-smi; then
  printf '\nSmoke test passed: nvidia-smi verified.\n'
else
  rc=$?
  printf '\n[FAIL] nvidia-smi exited with code %d.\n' "${rc}" >&2
  exit "${rc}"
fi
