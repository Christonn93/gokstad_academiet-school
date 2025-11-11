import nbformat as nbf
from pathlib import Path
from datetime import datetime

from start_dashboard import start_dashboard

# === Paths ===
BASE_DIR = Path(__file__).resolve().parents[1]
NOTEBOOKS_DIR = BASE_DIR / "notebooks"
DOCS_DIR = NOTEBOOKS_DIR / "docs"
ASSIGNMENTS_DIR = NOTEBOOKS_DIR / "school-documents" / "assignments"
LIVE_DIR = NOTEBOOKS_DIR / "live-sessions"
OUTPUT_FILE = NOTEBOOKS_DIR / "index.ipynb"

def build_links(folder: Path, icon: str):
    """Return a markdown list of all notebooks within a folder."""
    if not folder.exists():
        return "_(none yet)_"
    lines = []
    for file in sorted(folder.rglob("*.ipynb")):
        rel = file.relative_to(NOTEBOOKS_DIR)
        name = file.stem.replace("_", " ").title()
        lines.append(f"- {icon} [{name}]({rel.as_posix()})")
    return "\n".join(lines) if lines else "_(none yet)_"

def create_dashboard():
    nb = nbf.v4.new_notebook()
    cells = []

    # === Header ===
    header = f"""# 🎓 Gokstad Akademiet – Notebook Dashboard

Welcome to your interactive Gokstad Akademiet workspace!  
Generated: **{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}**

---
"""
    cells.append(nbf.v4.new_markdown_cell(header))

    # === Docs Section ===
    docs_links = build_links(DOCS_DIR, "📘")
    docs_cell = f"""## 📚 Documentation & Guides

{docs_links}

---
"""
    cells.append(nbf.v4.new_markdown_cell(docs_cell))

    # === Assignments Section ===
    assignment_links = build_links(ASSIGNMENTS_DIR, "🧩")
    assignments_cell = f"""## 🧩 Assignments

{assignment_links}

---
"""
    cells.append(nbf.v4.new_markdown_cell(assignments_cell))

    # === Live Sessions ===
    live_links = build_links(LIVE_DIR, "🎥")
    live_cell = f"""## 🎥 Live Sessions

{live_links}

---
"""
    cells.append(nbf.v4.new_markdown_cell(live_cell))

    # === Scripts & Tools ===
    scripts_section = f"""## ⚙️ Tools & Scripts

- 🧾 [Gemini PDF Watcher](../scripts/gemini_pdf_watcher.py)
- ⚙️ [Markdown → Notebook Generator](../scripts/md_to_notebooks.py)
- 🚀 [Dashboard Generator](../scripts/generate_dashboard.py)

---
"""
    cells.append(nbf.v4.new_markdown_cell(scripts_section))

    # === Meme Footer ===
    footer = """## ☕ Reflection

> _“So far so god?”_ 😄  
Remember to take breaks, drink coffee, and keep your commits small and meaningful.

---
_Generated automatically from your current folder structure._
"""
    cells.append(nbf.v4.new_markdown_cell(footer))

    nb["cells"] = cells
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        nbf.write(nb, f)

    print(f"✅ Dashboard updated: {OUTPUT_FILE.relative_to(BASE_DIR)}")

    if __name__ == "__main__":
        create_dashboard()
        start_dashboard()
