#!/bin/sh
# Build the Riemann website with Zensical into ./site (the folder GitHub Pages
# deploys, see .github/workflows/pages.yml).
#
#   ./build.sh          build into ./site
#   ./build.sh serve    live preview at http://localhost:8000/riemann-app/
#
# Zensical is installed into a private virtualenv (.venv, git-ignored) on first
# run; set ZENSICAL to use another zensical binary instead.
set -eu
cd "$(dirname "$0")"
VERSION=0.1.6
if [ -z "${ZENSICAL:-}" ]; then
  if [ ! -x .venv/bin/zensical ]; then
    if command -v uv >/dev/null 2>&1; then
      uv venv -q .venv && uv pip install -q --python .venv/bin/python "zensical==$VERSION"
    else
      python3 -m venv .venv && .venv/bin/pip install -q "zensical==$VERSION"
    fi
  fi
  ZENSICAL=.venv/bin/zensical
fi
if [ "${1:-}" = "serve" ]; then
  exec "$ZENSICAL" serve
fi
rm -rf site
"$ZENSICAL" build --clean
touch site/.nojekyll
echo "Built $(find site -name '*.html' | wc -l) pages into site/"
