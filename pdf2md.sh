#!/bin/sh
# Usage: pdf2md.sh <file.pdf> [-o <output dir>] [--images]
# readlink -f: resolve symlinks so the script still finds its files when linked onto PATH
S="$(dirname "$(readlink -f "$0" 2>/dev/null || echo "$0")")/skills/pdf2md/scripts/pdf2md.py"
if command -v uv >/dev/null 2>&1; then
  # --no-config: never read uv.toml/pyproject.toml from the (possibly untrusted) working directory
  exec uv run -q --no-config "$S" "$@"
fi
exec python3 "$S" "$@"
