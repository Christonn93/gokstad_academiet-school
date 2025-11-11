"""
generate_notebook_setup.py
────────────────────────────
Utility script that creates or refreshes the interactive Jupyter
notebook setup guide at:
    notebooks/guides/setup_guide.ipynb

Usage:
    python scripts/generate_notebook_setup.py

This ensures the setup_guide.ipynb file always stays synchronized
with the repository documentation standards.
"""

import json
from pathlib import Path

# === Notebook metadata ===
NOTEBOOK_PATH = Path("notebooks/guides/setup_guide.ipynb")

NOTEBOOK_PATH.parent.mkdir(parents=True, exist_ok=True)

# === Notebook cells ===
cells = [
    {
        "cell_type": "markdown",
        "source": [
            "# 🧰 Environment Setup Guide\n",
            "\n",
            "[![Python](https://img.shields.io/badge/Python-3.13-blue.svg?logo=python&logoColor=white)](https://www.python.org/)\n",
            "[![Jupyter](https://img.shields.io/badge/Jupyter-Interactive-orange.svg?logo=jupyter&logoColor=white)](https://jupyter.org/)\n",
            "[![JetBrains Educational Pack](https://img.shields.io/badge/JetBrains-Educational%20License-000000.svg?logo=jetbrains&logoColor=white)](https://www.jetbrains.com/community/education/)\n",
            "[![Gokstad Akademiet](https://img.shields.io/badge/Gokstad-Akademiet-0072ff.svg)](https://gokstad.no/)\n",
            "[![Author](https://img.shields.io/badge/Made%20by-Christopher%20Tønnesland-red)](https://github.com/chris-web-dev)\n",
            "\n",
            "---\n",
            "\n",
            "This notebook verifies your project setup step-by-step:\n",
            "\n",
            "✅ Check Python version  \n",
            "✅ Validate virtual environment  \n",
            "✅ Confirm installed packages  \n",
            "✅ Test JupyterLab & tools  \n",
            "✅ Check repo structure  \n",
            "\n",
            "> Run this notebook directly inside **JupyterLab** or **PyCharm Professional**.\n",
        ],
    },
    {"cell_type": "markdown", "source": ["## ⚙️ Step 1 — Check Python Version"]},
    {"cell_type": "code", "source": ["!python --version"]},
    {
        "cell_type": "markdown",
        "source": [
            "✅ Expected output should start with `Python 3.13`.  \n",
            "If not, ensure PyCharm or your terminal uses the correct interpreter:\n",
            "```\n",
            "<project_root>/.venv/Scripts/python.exe\n",
            "```",
        ],
    },
    {"cell_type": "markdown", "source": ["## 🧩 Step 2 — Verify Virtual Environment Activation"]},
    {
        "cell_type": "code",
        "source": [
            "import sys, os\n",
            "print('Python executable:', sys.executable)\n",
            "print('Is virtualenv active?', os.getenv('VIRTUAL_ENV') is not None)"
        ],
    },
    {
        "cell_type": "markdown",
        "source": [
            "If this returns `False`, activate manually:\n",
            "```bash\n",
            "source .venv/Scripts/activate  # Windows PowerShell: .\\.venv\\Scripts\\activate\n",
            "```",
        ],
    },
    {"cell_type": "markdown", "source": ["## 🧱 Step 3 — Check Installed Packages"]},
    {"cell_type": "code", "source": ["!pip list | head -20"]},
    {"cell_type": "markdown", "source": ["Expected to see `black`, `flake8`, `isort`, `pytest`, `jupyterlab` etc."]},
    {"cell_type": "markdown", "source": ["## 🧠 Step 4 — Test Python Execution"]},
    {
        "cell_type": "code",
        "source": [
            "import math\n",
            "radius = 5\n",
            "area = math.pi * radius**2\n",
            "print(f'Circle area with radius {radius} is {area:.2f}')"
        ],
    },
    {"cell_type": "markdown", "source": ["Expected: `Circle area with radius 5 is 78.54`"]},
    {"cell_type": "markdown", "source": ["## 🧰 Step 5 — Check Tool Availability"]},
    {
        "cell_type": "code",
        "source": [
            "!black --version\n",
            "!flake8 --version\n",
            "!pytest --version\n",
            "!isort --version"
        ],
    },
    {
        "cell_type": "markdown",
        "source": ["If any are missing:\n```bash\npip install black flake8 pytest isort\n```"],
    },
    {"cell_type": "markdown", "source": ["## 🧹 Step 6 — Check Project Structure"]},
    {
        "cell_type": "code",
        "source": [
            "import os\n",
            "expected = ['deliveries', 'notebooks', 'scripts', 'templates']\n",
            "missing = [f for f in expected if not os.path.exists(f)]\n",
            "print('Missing folders:', missing if missing else '✅ All folders present')"
        ],
    },
    {
        "cell_type": "markdown",
        "source": [
            "If any folders are missing, rebuild them:\n",
            "```bash\n",
            "python scripts/setup_school_structure.py\n",
            "```",
        ],
    },
    {"cell_type": "markdown", "source": ["## 🧾 Step 7 — Verify Git Connection"]},
    {"cell_type": "code", "source": ["!git status"]},
    {
        "cell_type": "markdown",
        "source": [
            "If not initialized:\n",
            "```bash\n",
            "git init\n",
            "git remote add origin https://github.com/<your-username>/gokstad_academiet-school.git\n",
            "git push -u origin main\n",
            "```",
        ],
    },
    {"cell_type": "markdown", "source": ["## ✅ Final Checklist"]},
    {
        "cell_type": "markdown",
        "source": [
            "| Check | Expected Result |\n",
            "|-------|------------------|\n",
            "| Python 3.13 | ✅ Installed |\n",
            "| .venv Active | ✅ True |\n",
            "| Packages Installed | ✅ Present |\n",
            "| Jupyter Works | ✅ Opens |\n",
            "| Tools Available | ✅ Yes |\n",
            "| Git Linked | ✅ Origin Connected |",
        ],
    },
    {
        "cell_type": "markdown",
        "source": [
            "---\n",
            "## 🧑‍💻 Author\n",
            "**Christopher Tønnesland**  \n",
            "🎓 Gokstad Akademiet, 2025  \n",
            "🛠️ JetBrains Educational License (valid until Aug 17, 2026)  \n",
            "[GitHub](https://github.com/chris-web-dev) • [LinkedIn](https://www.linkedin.com/in/christophertonnesland/)\n",
            "\n",
            "> _\"Setup once, learn forever — automation is the best teacher.\"_  \n",
            "> — **CT / Gokstad Akademiet**"
        ],
    },
]

# === Notebook metadata ===
notebook = {
    "cells": cells,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3 (ipykernel)",
            "language": "python",
            "name": "python3",
        },
        "language_info": {"name": "python", "version": "3.13"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

# === Write file ===
with open(NOTEBOOK_PATH, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=2, ensure_ascii=False)

print(f"✅ setup_guide.ipynb generated at: {NOTEBOOK_PATH.resolve()}")
