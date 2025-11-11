import nbformat as nbf
from pathlib import Path
from generate_dashboard import create_dashboard

def generate_notebook():
    # === Paths ===
    BASE_DIR = Path(__file__).resolve().parents[1]
    DOCS_GUIDES = BASE_DIR / "docs" / "guides"
    NOTEBOOKS_DIR = BASE_DIR / "notebooks" / "guides"

    # === Markdown files to include ===
    md_files = [
        BASE_DIR / "README.md",
        DOCS_GUIDES / "repository_usage_guide.md",
        DOCS_GUIDES / "enviorment_guide.md",
        DOCS_GUIDES / "use_gemini.md",
        DOCS_GUIDES / "gokstad_pdf_to_notebook_pipeline.md",
        BASE_DIR / "GEMINI.md"
    ]

    NOTEBOOKS_DIR.mkdir(parents=True, exist_ok=True)

    # === Convert each Markdown file into its own .ipynb ===
    for md_path in md_files:
        if not md_path.exists():
            print(f"⚠️ Skipping missing file: {md_path}")
            continue

        # Read Markdown content
        markdown_content = md_path.read_text(encoding="utf-8")

        # Create Notebook
        nb = nbf.v4.new_notebook()
        cells = []

        title = f"# 📘 {md_path.stem.replace('_', ' ').title()}\n"
        header = f"{title}\n**Source:** `{md_path.relative_to(BASE_DIR)}`\n\n---\n"
        cells.append(nbf.v4.new_markdown_cell(header))
        cells.append(nbf.v4.new_markdown_cell(markdown_content))
        cells.append(
            nbf.v4.new_markdown_cell(
                "---\n⭐ **Reflection:**\n\nThis notebook was generated automatically from its Markdown source.\n"
            )
        )
        nb["cells"] = cells

        # Output path
        output_path = NOTEBOOKS_DIR / f"{md_path.stem}.ipynb"
        with open(output_path, "w", encoding="utf-8") as f:
            nbf.write(nb, f)

        print(f"✅ Created: {output_path.relative_to(BASE_DIR)}")

    print("\n🎓 All Markdown guides converted into notebooks successfully.")


if __name__ == "__main__":
    try:
        generate_notebook()
        if generate_notebook:
            create_dashboard()
    except Exception as e:
        print(e)