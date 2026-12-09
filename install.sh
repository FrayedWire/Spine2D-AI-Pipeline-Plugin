#!/usr/bin/env bash
set -euo pipefail

REPO_SPEC="github:Debadri-Redapple/Spine2D-AI-Pipeline-Plugin"

if ! command -v node >/dev/null 2>&1; then
  echo "Node.js (>= 20) is required to run the Spine2D AI Pipeline installer."
  if [[ "$(uname -s)" == "Darwin" ]] && command -v brew >/dev/null 2>&1; then
    read -r -p "Install Node.js via Homebrew now? (Y/n) " ans
    if [[ -z "$ans" || "$ans" =~ ^[Yy]$ ]]; then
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
  exec node "$SCRIPT_DIR/bin/cli.js" "$@"
else
  echo "Launching Spine2D AI Pipeline installer from $REPO_SPEC..."
  exec npx --yes "$REPO_SPEC" "$@"
fi
