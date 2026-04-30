#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

python3 -m pip install --user --upgrade .

echo
echo "Installed. Run:"
echo "  linux-gaming-boost"
