#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
./scripts/install.sh --check
test "$(git branch --show-current)" = main && test -z "$(git status --porcelain)" || {
    echo "Update requires a clean main checkout." >&2
    exit 1
}
git pull --ff-only origin main
./scripts/install.sh --check
