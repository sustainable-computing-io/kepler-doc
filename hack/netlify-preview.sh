#!/usr/bin/env bash
# Build a versioned preview into site/, as mike lays out gh-pages.
# Commits only to a local gh-pages branch; nothing is pushed.

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

git config user.name >/dev/null || git config user.name "netlify"
git config user.email >/dev/null || git config user.email "netlify@localhost"

tag="$(hack/kepler-tag.sh)"
mike deploy --update-aliases --alias-type=copy "${tag%.*}" latest
mike set-default latest

rm -rf site
mkdir site
git archive gh-pages | tar -x -C site
