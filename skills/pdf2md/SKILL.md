---
name: pdf2md
description: Convert PDF files to Markdown (headings, lists, tables, optional images). Use when the user wants to read, summarize, extract, or convert the contents of a .pdf file, or asks for a PDF as Markdown.
---

# pdf2md

Convert a PDF to Markdown with the bundled script (uses `pymupdf4llm`).

## Run

Preferred (uv installs the dependency automatically):

```bash
uv run scripts/pdf2md.py input.pdf                # writes input.md next to the PDF
uv run scripts/pdf2md.py input.pdf -o out.md      # custom output path
uv run scripts/pdf2md.py input.pdf -o -           # print to stdout
uv run scripts/pdf2md.py input.pdf --images       # also extract images to <out>_images/
```

Without uv:

```bash
pip install pymupdf4llm
python scripts/pdf2md.py input.pdf
```

`scripts/` is relative to this skill's directory; resolve it to an absolute path before running.

## Notes

- Scanned (image-only) PDFs produce little or no text; this script does not OCR. Tell the user if the output is empty.
- For many PDFs, run the script once per file.
- After converting, read the generated `.md` instead of the PDF when answering questions about it.
