#!/usr/bin/env bash
set -euo pipefail

ARCHIVE_URL="https://github.com/FrayedWire/Spine2D-AI-Pipeline-Plugin/archive/refs/heads/main.tar.gz"

tty_read() {
  if [[ -r /dev/tty ]]; then
    read -r "$@" </dev/tty
  else
    read -r "$@"
  fi
}

if ! command -v node >/dev/null 2>&1; then
  echo "Node.js (>= 20) is required to run the Spine2D AI Pipeline installer."
  if [[ "$(uname -s)" == "Darwin" ]] && command -v brew >/dev/null 2>&1; then
    printf "Install Node.js via Homebrew now? (Y/n) "
    tty_read ans
    if [[ -z "${ans:-}" || "$ans" =~ ^[Yy]$ ]]; then
      brew install node
    else
      echo "Please install Node.js from https://nodejs.org and re-run."
      exit 1
    fi
  else
    echo "Please install Node.js (>= 20) from https://nodejs.org (or your package manager) and re-run."
    exit 1
  fi
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || pwd)"
if [[ -f "$SCRIPT_DIR/bin/cli.js" && -f "$SCRIPT_DIR/package.json" ]]; then
  cd "$SCRIPT_DIR"
  if [[ ! -d "$SCRIPT_DIR/node_modules" ]]; then
    echo "Installing CLI runtime dependencies..."
    npm install --omit=dev --no-audit --no-fund
  fi
  if [[ -r /dev/tty ]]; then
    exec node "$SCRIPT_DIR/bin/cli.js" "$@" </dev/tty
  else
    exec node "$SCRIPT_DIR/bin/cli.js" "$@"
  fi
else
  TMP_DIR="$(mktemp -d)"
  trap 'rm -rf "$TMP_DIR"' EXIT

  echo "Downloading Spine2D AI Pipeline Plugin..."
  curl -fsSL "$ARCHIVE_URL" -o "$TMP_DIR/bundle.tar.gz"
  tar -xzf "$TMP_DIR/bundle.tar.gz" -C "$TMP_DIR"

  BUNDLE_ROOT="$(find "$TMP_DIR" -mindepth 1 -maxdepth 1 -type d | head -n 1)"
  if [[ -z "$BUNDLE_ROOT" ]]; then
    echo "Downloaded archive did not contain the expected plugin directory." >&2
    exit 1
  fi

  cd "$BUNDLE_ROOT"
  echo "Preparing installer..."
  npm install --omit=dev --no-audit --no-fund --silent

  export SPINE2D_EPHEMERAL=1
  if [[ -r /dev/tty ]]; then
    node "$BUNDLE_ROOT/bin/cli.js" "$@" </dev/tty
  else
    node "$BUNDLE_ROOT/bin/cli.js" "$@"
  fi
fi
