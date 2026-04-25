#!/usr/bin/env bash
# Create a standalone zip of the Presidential Research app.
# Output: presidents-app.zip in the current directory.
#
# Usage (from repo root):
#   bash tools/presidents/package.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="presidents-app.zip"

cd "$SCRIPT_DIR"

echo "==> Packaging presidential research app..."

zip -r "../../../${OUT}" . \
  --exclude "*.pyc" \
  --exclude "__pycache__/*" \
  --exclude ".DS_Store"

echo "==> Created: ${OUT}"
echo ""
echo "Contents:"
unzip -l "../../../${OUT}" | tail -n +4 | head -40
