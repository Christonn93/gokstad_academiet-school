# 🎓 Gokstad Akademiet — School Repository

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg?logo=python&logoColor=white)](https://www.python.org/) [![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-orange.svg?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![License](https://img.shields.io/badge/License-Educational%20Use-lightgrey.svg)](https://www.jetbrains.com/community/education/)
[![JetBrains Educational Pack](https://img.shields.io/badge/JetBrains-Educational%20License-000000.svg?logo=jetbrains&logoColor=white)](https://www.jetbrains.com/community/education/)
[![Made with ❤️ by ChrisDev](https://img.shields.io/badge/Made%20with-%E2%9D%A4-red)](https://github.com/chris-web-dev)

---

Welcome to your **Gokstad Akademiet** learning environment — a structured, professional-grade repository designed for coursework, deliveries, lessons, and live coding sessions.
It merges academic structure with real-world software development practices using **Jupyter**, **PyCharm**, and **modern Python tooling**.

---

## 🚀 Purpose

This repository helps you:

- Organize all assignments per semester with **independent virtual environments**
- Keep lessons, code examples, and documentation in one place
- Ensure your work is **reproducible**, **clean**, and **ready for submission**

Everything follows professional developer standards, aligned with academic requirements.

---

## 🧩 Folder Structure

```text
gokstad_academiet-school/
├─ .venv/                          # Base virtual environment (locked, Jupyter + tools)
├─ deliveries/
│  ├─ semester_1/
│  │  ├─ delivery_1/
│  │  │  ├─ venv/
│  │  │  ├─ main.py
│  │  │  ├─ src/
│  │  │  ├─ tests/
│  │  │  └─ pyproject.toml
│  │  ├─ delivery_2/
│  ├─ semester_2/
│  ├─ semester_3/
│  └─ semester_4/
│
├─ notebooks/
│  ├─ docs/                        # Setup + reference notebooks
│  ├─ lessons/                     # Learning notebooks
│  ├─ livesessions/                # Weekly session materials
│  ├─ task_help_lessons/           # Troubleshooting & examples
│  ├─ utils/                       # Notebook helper scripts
│  ├─ index.ipynb                  # Central dashboard for navigation
│
├─ templates/                      # Project templates for new deliveries
│  ├─ delivery_1/
│  │  ├─ data/
│  │  ├─ src/
│  │  │  └─ main.py
│  │  ├─ tests/
│  │  ├─ README.MD
│  │  └─ pyproject.toml
│
├─ scripts/                        # Setup & maintenance utilities
│
├─ base_venv.lock.txt              # Locked list of packages for base .venv
├─ repository_usage_guide.md       # Detailed workflow and usage manual
├─ requirements.txt
├─ pyproject.toml
└─ README.md
```

---

## ⚙️ Quick Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/christonn93/gokstad_academiet-school.git
   cd gokstad_academiet-school
   ```

2. **Initialize the base environment**

   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install -r base_venv.lock.txt
   ```

3. **Launch JupyterLab**

   ```bash
   jupyter lab
   ```

Or open `.ipynb` files directly inside **PyCharm Professional** with your project interpreter.

---

## 🧠 Delivery Environments

Each delivery (assignment) contains its own `venv/` and `pyproject.toml` for **total isolation**:

```bash
cd deliveries/semester_1/delivery_1
python -m venv venv
.\venv\Scripts\activate
pip install -r ../../../../base_venv.lock.txt
```

Now your assignment environment is clean, reproducible, and separate from the rest of the course.

---

## 🧰 Tools in the Base `.venv`

| Tool           | Purpose                     |
|----------------|-----------------------------|
| **black**      | Code formatter              |
| **flake8**     | Linter for style and errors |
| **isort**      | Import sorter               |
| **pytest**     | Test framework              |
| **jupyterlab** | Notebook environment        |

---

## 🧱 Commands Cheat Sheet

| Task                    | Command   |
|-------------------------|-----------|
| Run tests in a delivery | `pytest`  |
| Format all code         | `black .` |
| Lint project            | `flake8`  |
| Sort imports            | `isort .` |

---

## 🧭 Navigation Overview

| Section       | Description                              |
|---------------|------------------------------------------|
| `deliveries/` | Each semester’s assignments              |
| `notebooks/`  | Interactive lessons, resources, and docs |
| `scripts/`    | Project automation and structure setup   |
| `templates/`  | Pre-built delivery folder templates      |

---

## 📚 Educational Context

This project uses a **JetBrains Educational License** (valid until **August 17, 2026**) and is intended for educational use at **Gokstad Akademiet**. It integrates modern software practices — versioning, environment management, testing, and clean
documentation — into an academic workflow.

---

## 🧑‍💻 Author

**Christopher Tønnesland** JetBrains Educational License Holder 📧 [LinkedIn](https://www.linkedin.com/in/christophertonnesland/) 📦 [GitHub](https://github.com/chris-web-dev)

---

> _“Code neatly. Learn deeply. Deliver cleanly.”_ — **CT / Gokstad Akademiet**

```
gokstad_academiet-school
├─ .idea
│  ├─ gokstad_academiet-school.iml
│  ├─ inspectionProfiles
│  │  └─ profiles_settings.xml
│  ├─ material_theme_project_new.xml
│  ├─ misc.xml
│  ├─ modules.xml
│  ├─ vcs.xml
│  └─ workspace.xml
├─ base_venv.lock.txt
├─ deliveries
│  ├─ semester_1
│  │  ├─ delivery_1
│  │  │  ├─ main.py
│  │  │  └─ pyproject.toml
│  │  ├─ delivery_2
│  │  │  ├─ main.py
│  │  │  └─ pyproject.toml
│  │  └─ delivery_3
│  │     ├─ data
│  │     ├─ pyproject.toml
│  │     ├─ README.MD
│  │     ├─ requirements.txt
│  │     ├─ src
│  │     │  └─ main.py
│  │     └─ tests
│  ├─ semester_2
│  ├─ semester_3
│  └─ semester_4
├─ docs
│  ├─ guides
│  │  ├─ repository_usage_guide.md
│  │  ├─ setup_guide.md
│  │  └─ use_gemini.md
│  └─ school-documents
│     ├─ assignments
│     │  ├─ Arbeidskrav2Backend-17-10-2025.pdf
│     │  └─ Python2025Arbeidskrav1Nett.pdf
│     └─ tasks
│        ├─ FlaskOppgaverUke39.pdf
│        ├─ flask_exercises.pdf
│        ├─ OppgaverOOP_Python.pdf
│        ├─ oppgaverUke34.pdf
│        ├─ oppgaveruke35.pdf
│        ├─ Oppgaveruke36.pdf
│        └─ Oppgaveruke37.pdf
├─ GEMINI.md
├─ notebooks
│  ├─ docs
│  │  └─ setup_guide.ipynb
│  ├─ index.ipynb
│  ├─ lessons
│  │  └─ subject_overview.ipynb
│  ├─ live-sessions
│  │  └─ _index.ipynb
│  ├─ my-notes
│  │  └─ live-sessions
│  │     ├─ monday
│  │     │  └─ data_modeling.ipynb
│  │     └─ thursday
│  ├─ school-documents
│  │  ├─ assignments
│  │  └─ tasks
│  │     └─ week_46.ipynb
│  └─ utils
├─ pyproject.toml
├─ README.md
├─ requirements.txt
├─ scripts
│  ├─ batch_pdf_to_notebook.py
│  ├─ create_delivery.py
│  ├─ gemini_agent.py
│  ├─ generate_folder_structure.py
│  ├─ generate_notebook_setup.py
│  ├─ pdf_to_notebook_interactive.py
│  └─ setup_school_structure.py
└─ templates
   └─ delivery_template
      ├─ data
      ├─ pyproject.toml
      ├─ README.MD
      ├─ requirements.txt
      ├─ src
      │  └─ main.py
      └─ tests

```