#!/usr/bin/env -S uv run --no-config --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=2.2"]  # ships the pymupdf4llm module since 2.x
# ///
"""Convert a PDF to Markdown. Usage: pdf2md.py input.pdf [-o output_dir] [--images]"""
import argparse
import sys
from pathlib import Path

try:
    import pymupdf
    import pymupdf4llm
except ImportError:
    sys.exit("error: pymupdf>=2.2 not installed. Install uv (recommended) or run: pip install pymupdf")


def main() -> int:
    p = argparse.ArgumentParser(prog="pdf2md", description="Convert PDF to Markdown")
    p.add_argument("file", type=Path, help="input PDF file")
    p.add_argument("-o", "--output", type=Path, help="directory to save the .md file (default: same as the PDF)")
    p.add_argument("--images", action="store_true", help="also extract images to <name>_images/")
    a = p.parse_args()

    if not a.file.is_file():
        sys.exit(f"error: not a file: {a.file}")

    out_dir = a.output or a.file.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{a.file.stem}.md"

    kwargs = {}
    if a.images:
        img_dir = out_dir / f"{a.file.stem}_images"
        img_dir.mkdir(exist_ok=True)
        kwargs = {"write_images": True, "image_path": str(img_dir)}

    pymupdf.set_messages(stream=sys.stderr)  # parser warnings default to stdout
    md = pymupdf4llm.to_markdown(str(a.file), **kwargs)
    out.write_text(md, encoding="utf-8")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
