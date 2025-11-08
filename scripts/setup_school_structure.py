import os
from pathlib import Path
from textwrap import dedent

# === Project root ===
ROOT = Path(__file__).resolve().parents[1]

# === Folder structure ===
FOLDERS = [
    # Deliveries
    "deliveries/semester_1/delivery_1/src",
    "deliveries/semester_1/delivery_1/tests",
    "deliveries/semester_1/delivery_1/data",
    "deliveries/semester_1/delivery_2/src",
    "deliveries/semester_1/delivery_2/tests",
    "deliveries/semester_1/delivery_2/data",
    "deliveries/semester_2",
    "deliveries/semester_3",

    # Notebooks
    "notebooks/live-sessions/monday",
    "notebooks/live-sessions/thursday",
    "notebooks/lessons",
    "notebooks/task-help-lessons",
    "notebooks/docs",
    "notebooks/utils",
]

# === Default notebook templates ===
NOTEBOOKS = {
    "notebooks/index.ipynb.ipynb": dedent("""\
        {
          "cells": [
            {
              "cell_type": "markdown",
              "metadata": {},
              "source": [
                "# 📚 Gokstad Akademiet School Notebook Index\\n",
                "Welcome to your interactive school workspace!\\n\\n",
                "## Sections\\n",
                "- [Lessons](lessons/subject_overview.ipynb)\\n",
                "- [Live Sessions](live-sessions/_index.ipynb)\\n",
                "- [Task Help](task-help-lessons/_index.ipynb)\\n",
                "- [Docs](docs/setup_guide.ipynb)\\n"
              ]
            }
          ],
          "metadata": {
            "kernelspec": {
              "display_name": "Python 3 (ipykernel)",
              "language": "python",
              "name": "python3"
            }
          },
          "nbformat": 4,
          "nbformat_minor": 5
        }
    """),

    "notebooks/live-sessions/_index.ipynb": dedent("""\
        {
          "cells": [
            {
              "cell_type": "markdown",
              "metadata": {},
              "source": [
                "# 🧑‍🏫 Live Sessions Index\\n",
                "## Monday\\n",
                "- [Notes](monday/notes_monday.ipynb)\\n",
                "- [Code Snippets](monday/code_snippets.ipynb)\\n\\n",
                "## Thursday\\n",
                "- [Notes](thursday/notes_thursday.ipynb)\\n",
                "- [Code Snippets](thursday/code_snippets.ipynb)"
              ]
            }
          ],
          "metadata": {},
          "nbformat": 4,
          "nbformat_minor": 5
        }
    """),

    "notebooks/docs/setup_guide.ipynb": dedent("""\
        {
          "cells": [
            {
              "cell_type": "markdown",
              "metadata": {},
              "source": [
                "# ⚙️ Setup Guide\\n",
                "This notebook explains how to initialize your environment, install dependencies, and run code safely.\\n\\n",
                "1. Activate your venv with `source .venv/Scripts/activate`\\n",
                "2. Run `pip install -r base_venv.lock.txt`\\n",
                "3. Open notebooks under `/notebooks` using PyCharm or JupyterLab.\\n"
              ]
            }
          ],
          "metadata": {},
          "nbformat": 4,
          "nbformat_minor": 5
        }
    """),

    "notebooks/lessons/subject_overview.ipynb": dedent("""\
        {
          "cells": [
            {
              "cell_type": "markdown",
              "metadata": {},
              "source": [
                "# 📘 Subject Overview\\n",
                "Each notebook here contains lessons, explanations, and examples related to your coursework."
              ]
            }
          ],
          "metadata": {},
          "nbformat": 4,
          "nbformat_minor": 5
        }
    """),

    "notebooks/task-help-lessons/_index.ipynb": dedent("""\
        {
          "cells": [
            {
              "cell_type": "markdown",
              "metadata": {},
              "source": [
                "# 🧩 Task Help Notebooks\\n",
                "Use these notebooks for examples, debugging, and references tied to specific assignments."
              ]
            }
          ],
          "metadata": {},
          "nbformat": 4,
          "nbformat_minor": 5
        }
    """)
}


def create_folders():
    for folder in FOLDERS:
        path = ROOT / folder
        path.mkdir(parents=True, exist_ok=True)
        print(f"📁 Created: {path.relative_to(ROOT)}")


def create_notebooks():
    for path, content in NOTEBOOKS.items():
        nb_path = ROOT / path
        if not nb_path.exists():
            nb_path.write_text(content, encoding="utf-8")
            print(f"📓 Created: {nb_path.relative_to(ROOT)}")
        else:
            print(f"⚠️ Skipped (already exists): {nb_path.relative_to(ROOT)}")


def create_pyprojects():
    for delivery in ROOT.glob("deliveries/semester_1/delivery_*"):
        pyproject = delivery / "pyproject.toml"
        if not pyproject.exists():
            pyproject.write_text(dedent("""\
                [project]
                name = "delivery_project"
                version = "0.1.0"
                description = "Gokstad Akademiet Delivery Assignment"
                authors = [{ name = "Student" }]
                dependencies = []

                [build-system]
                requires = ["setuptools", "wheel"]
                build-backend = "setuptools.build_meta"
            """))
            print(f"🧾 Added: {pyproject.relative_to(ROOT)}")


def main():
    print("🔧 Setting up project structure...\n")
    create_folders()
    create_notebooks()
    create_pyprojects()
    print("\n✅ Setup complete! Ready for notebooks and deliveries.")


if __name__ == "__main__":
    main()
