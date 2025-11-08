"""
Utility CLI:
- Convert a PDF to a Jupyter notebook and place it under notebooks/tasks or notebooks/deliveries
- Create a new delivery folder from templates/delivery-template into deliveries/semester_X/delivery_Y

Usage:
  python scripts/school_manager.py --pdf docs/school-documents/tasks/Week_05.pdf --category tasks
  python scripts/school_manager.py --new 2 1
"""

from __future__ import annotations
import argparse
import shutil
from pathlib import Path
from datetime import datetime

import nbformat as nbf

# Optional import; only needed for --pdf
def _read_pdf_text(pdf_path: Path) -> list[str]:
    try:
        from pdfminer.high_level import extract_pages
        from pdfminer.layout import LTTextContainer
    except Exception as e:
        raise SystemExit(
            "pdfminer.six is required for PDF parsing. "
            "Install it with: pip install pdfminer.six\n"
            f"Import error: {e}"
        )

    pages = []
    for page_layout in extract_pages(str(pdf_path)):
        chunks = []
        for element in page_layout:
            if isinstance(element, LTTextContainer):
                chunks.append(element.get_text())
        pages.append("".join(chunks).strip())
    return pages


ROOT = Path(__file__).resolve().parents[1]


def pdf_to_notebook(pdf: Path, category: str) -> Path:
    pdf = pdf.resolve()
    if not pdf.exists():
        raise FileNotFoundError(f"PDF not found: {pdf}")

    # Target dir
    if category not in {"tasks", "deliveries"}:
        raise ValueError("category must be 'tasks' or 'deliveries'")

    nb_dir = ROOT / "notebooks" / category
    nb_dir.mkdir(parents=True, exist_ok=True)

    stem = pdf.stem.replace(" ", "_")
    out_nb = nb_dir / f"{stem}.ipynb"

    pages = _read_pdf_text(pdf)

    nb = nbf.v4.new_notebook()
    nb["metadata"] = {
        "language_info": {"name": "python", "version": "3.13"},
        "kernelspec": {
            "display_name": "Python 3 (ipykernel)",
            "language": "python",
            "name": "python3",
        },
    }

    # Title cell
    title = f"# {stem}\n\n*Created from PDF:* `{pdf.name}`  \n*Generated:* {datetime.now():%Y-%m-%d %H:%M}\n"
    nb.cells.append(nbf.v4.new_markdown_cell(title))

    # Page cells
    if pages:
        for i, text in enumerate(pages, start=1):
            md = f"## Page {i}\n\n```\n{text}\n```"
            nb.cells.append(nbf.v4.new_markdown_cell(md))
    else:
        nb.cells.append(nbf.v4.new_markdown_cell("_No extractable text found._"))

    # Workspace cell for notes/solutions
    nb.cells.append(
        nbf.v4.new_markdown_cell("## Notes / Work\nWrite your analysis or code below.")
    )
    nb.cells.append(nbf.v4.new_code_cell("# Your code here"))

    with out_nb.open("w", encoding="utf-8") as f:
        nbf.write(nb, f)

    print(f"✅ Notebook written: {out_nb}")
    return out_nb


def create_delivery(semester: int, delivery: int) -> Path:
    if semester < 1 or delivery < 1:
        raise ValueError("semester and delivery must be >= 1")

    target = ROOT / "deliveries" / f"semester_{semester}" / f"delivery_{delivery}"
    if target.exists():
        print(f"⚠️  Already exists: {target}")
        return target

    template = ROOT / "templates" / "delivery-template"
    if not template.exists():
        raise FileNotFoundError(f"Template missing: {template}")

    shutil.copytree(template, target)

    # Optionally, tweak placeholders inside copied files
    main_py = target / "main.py"
    if main_py.exists():
        content = main_py.read_text(encoding="utf-8")
        content = content.replace("{{SEMESTER}}", str(semester)).replace("{{DELIVERY}}", str(delivery))
        main_py.write_text(content, encoding="utf-8")

    print(f"✅ Delivery created at: {target}")
    return target


def main():
    parser = argparse.ArgumentParser(description="School utility manager")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_pdf = sub.add_parser("pdf", help="Convert a PDF to a notebook")
    p_pdf.add_argument("pdf_path", type=str, help="Path to the PDF")
    p_pdf.add_argument("--category", choices=["tasks", "deliveries"], default="tasks")

    p_new = sub.add_parser("new", help="Create a new delivery from template")
    p_new.add_argument("semester", type=int)
    p_new.add_argument("delivery", type=int)

    args = parser.parse_args()

    if args.cmd == "pdf":
        pdf_to_notebook(Path(args.pdf_path), args.category)
    elif args.cmd == "new":
        create_delivery(args.semester, args.delivery)


if __name__ == "__main__":
    main()
