#!/usr/bin/env sh
# Serve the site locally at http://localhost:8000
set -e
cd "$(dirname "$0")/.."
python3 -m http.server "${PORT:-8000}"
