#!/usr/bin/env sh
# Install the AI4Science HPC CLI with uv on Linux or macOS.
# Windows users should use install.ps1 instead.
set -eu

REPO="${AI4SCIENCE_HPC_REPO:-PKU-YuanGroup/AI4S-Infra}"

if ! command -v uv >/dev/null 2>&1; then
  if ! command -v curl >/dev/null 2>&1; then
    echo "curl is required to install uv." >&2
    exit 1
  fi
  echo "Installing uv..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
fi

# Keep the tool executable discoverable immediately after installation.
export PATH="$HOME/.local/bin:$PATH"

install_from_wheels() {
  wheel_dir="$1"
  uv tool install --force --python 3.11 --find-links "$wheel_dir" "ai4science-hpc[esp,vasp]"
}

if [ -n "${AI4SCIENCE_HPC_WHEEL_DIR:-}" ]; then
  install_from_wheels "$AI4SCIENCE_HPC_WHEEL_DIR"
else
  if ! command -v curl >/dev/null 2>&1; then
    echo "curl is required to download the release wheels." >&2
    exit 1
  fi

  VERSION="${AI4SCIENCE_HPC_VERSION:-}"
  if [ -z "$VERSION" ]; then
    latest_url="$(curl -fsSIL -o /dev/null -w '%{url_effective}' \
      "https://github.com/${REPO}/releases/latest" 2>/dev/null || true)"
    VERSION="${latest_url##*/}"
  fi
  if [ -z "$VERSION" ] || [ "$VERSION" = "latest" ]; then
    release_json="$(curl -fsSL "https://api.github.com/repos/${REPO}/releases/latest" 2>/dev/null || true)"
    VERSION="$(printf '%s\n' "$release_json" | \
      sed -n 's/.*"tag_name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -n 1)"
  fi
  VERSION="${VERSION#v}"
  if [ -z "$VERSION" ] || [ "$VERSION" = "latest" ]; then
    echo "failed to determine the AI4Science HPC release version." >&2
    exit 1
  fi

  RELEASE_BASE="${AI4SCIENCE_HPC_RELEASE_BASE:-https://github.com/${REPO}/releases/download/v${VERSION}}"
  tmp_dir="$(mktemp -d)"
  trap 'rm -rf "$tmp_dir"' EXIT
  echo "Installing AI4Science HPC ${VERSION} from GitHub release wheels..."
  curl -fsSL "$RELEASE_BASE/ai4science_hpc_common-${VERSION}-py3-none-any.whl" \
    -o "$tmp_dir/ai4science_hpc_common-${VERSION}-py3-none-any.whl"
  curl -fsSL "$RELEASE_BASE/ai4science_hpc-${VERSION}-py3-none-any.whl" \
    -o "$tmp_dir/ai4science_hpc-${VERSION}-py3-none-any.whl"
  install_from_wheels "$tmp_dir"
fi

echo "Installed. Next: ai4science-hpc key set"
