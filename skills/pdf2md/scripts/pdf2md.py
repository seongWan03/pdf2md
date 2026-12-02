#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf4llm>=0.0.17"]
# ///
"""Convert a PDF to Markdown. Usage: pdf2md.py input.pdf [-o output.md] [--images]"""
import argparse
import sys
from pathlib import Path

import pymupdf
import pymupdf4llm


def main() -> int:
    p = argparse.ArgumentParser(description="Convert PDF to Markdown")
    p.add_argument("pdf", type=Path)
    p.add_argument("-o", "--output", type=Path, help="output .md path (default: <pdf>.md, '-' for stdout)")
    p.add_argument("--images", action="store_true", help="extract images next to the output file")
    a = p.parse_args()

    if not a.pdf.is_file():
        sys.exit(f"error: not a file: {a.pdf}")

    out = a.output or a.pdf.with_suffix(".md")
    kwargs = {}
    if a.images and str(out) != "-":
        img_dir = out.parent / f"{out.stem}_images"
        img_dir.mkdir(parents=True, exist_ok=True)
        kwargs = {"write_images": True, "image_path": str(img_dir)}

    pymupdf.set_messages(stream=sys.stderr)  # parser warnings default to stdout; keep it clean for '-o -'
    md = pymupdf4llm.to_markdown(str(a.pdf), **kwargs)

    if str(out) == "-":
        sys.stdout.write(md)
    else:
        out.write_text(md, encoding="utf-8")
        print(f"wrote {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
