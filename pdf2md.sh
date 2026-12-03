#!/bin/sh
# Usage: pdf2md.sh -F <file.pdf> [-L <output dir>] [--images]
S="$(cd "$(dirname "$0")" && pwd)/skills/pdf2md/scripts/pdf2md.py"
if command -v uv >/dev/null 2>&1; then
  exec uv run -q "$S" "$@"
fi
exec python3 "$S" "$@"
