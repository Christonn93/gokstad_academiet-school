"""
pdf_to_notebook.py
────────────────────────────
Converts a given PDF file into a Jupyter Notebook (.ipynb)
Each page is parsed as markdown cells, ready for annotation or solving tasks.

Usage:
    python scripts/pdf_to_notebook.py path/to/file.pdf --category tasks
"""

import sys
import os
from pathlib import Path
import json
from pdfminer.high_level import extract_text

def pdf_to_notebook(pdf_path: Path, category: str):
    if not pdf_path.exists():
        print(f"❌ File not found: {pdf_path}")
        return

    output_dir = Path(f"notebooks/{category}/{pdf_path.stem}")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{pdf_path.stem}.ipynb"

    # Extract text from PDF
    print(f"📄 Extracting text from {pdf_path.name}...")
    text = extract_text(str(pdf_path)).strip()

    # Split into rough pages
    pages = [page.strip() for page in text.split("\f") if page.strip()]

    # Convert to markdown cells
    cells = []
    for i, page in enumerate(pages, start=1):
        cells.append({
            "cell_type": "markdown",
            "metadata": {},
            "source": [f"## 📘 Page {i}\n\n", page]
        })

    # Add an empty code cell for student work
    cells.append({
        "cell_type": "code",
        "metadata": {},
        "source": ["# Your code or notes here\n"],
        "outputs": [],
        "execution_count": None
    })

    # Build notebook structure
    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3 (ipykernel)",
                "language": "python",
                "name": "python3"
            },
            "language_info": {"name": "python", "version": "3.13"}
        },
        "nbformat": 4,
        "nbformat_minor": 5
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(notebook, f, indent=2, ensure_ascii=False)

    print(f"✅ Notebook created: {output_file.relative_to(Path.cwd())}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/pdf_to_notebook.py <path_to_pdf> [--category tasks|deliveries]")
        sys.exit(1)

    pdf_path = Path(sys.argv[1])
    category = "tasks"
    if len(sys.argv) > 2 and sys.argv[2] == "--category" and len(sys.argv) > 3:
        category = sys.argv[3]

    pdf_to_notebook(pdf_path, category)


if __name__ == "__main__":
    main()
