# 🧭 Repository Usage Guide

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg?logo=python&logoColor=white)](https://www.python.org/) [![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-orange.svg?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![JetBrains Educational Pack](https://img.shields.io/badge/JetBrains-Educational%20License-000000.svg?logo=jetbrains&logoColor=white)](https://www.jetbrains.com/community/education/)
[![Gokstad Akademiet](https://img.shields.io/badge/Gokstad-Akademiet-0072ff.svg)](https://gokstad.no/) [![Made with ❤️ by ChrisDev](https://img.shields.io/badge/Made%20with-%E2%9D%A4-red)](https://github.com/chris-web-dev)

---

This document serves as a **comprehensive companion** to the main `README.md`.
It explains **how to use**, **maintain**, and **extend** your `gokstad_academiet-school` repository — covering everything from setup, isolation, updates, and submissions.

---

## 🎯 1. Repository Philosophy

This workspace follows three core principles:

| Principle              | Description                                                                                   |
|------------------------|-----------------------------------------------------------------------------------------------|
| 🧩 **Isolation**       | Each assignment (delivery) runs in its **own virtual environment** with its own dependencies. |
| 🧪 **Reproducibility** | Any notebook or script can be re-run exactly using the locked `base_venv.lock.txt`.           |
| 📖 **Transparency**    | Teachers and collaborators can open any notebook and see results inline — no hidden steps.    |

The result is a **professional academic environment** built like a real-world development repository.

---

## 📂 2. Folder Structure Recap

```text
gokstad_academiet-school/
├─ .venv/                      # Global Jupyter + tooling environment
├─ deliveries/                 # Semester-based assignment work
│  ├─ semester_1/
│  │  ├─ delivery_1/
│  │  ├─ delivery_2/
│  ├─ semester_2/
│  └─ semester_3/
│
├─ notebooks/                  # Interactive notebooks and learning materials
│  ├─ lessons/
│  ├─ live-sessions/
│  ├─ task_help_lessons/
│  ├─ docs/
│  ├─ school-documents/        # Auto-generated from PDF assignments
│  │  ├─ assignments/
│  │  └─ tasks/
│  ├─ utils/
│  └─ index.ipynb
│
├─ docs/                       # Course materials and PDFs
│  └─ school-documents/
│     ├─ assignments/          # PDF assignments for conversion
│     └─ tasks/                # PDF tasks for conversion
│
├─ templates/                  # Templates for new deliveries or lessons
├─ scripts/                    # Setup, automation & conversion scripts
│  ├─ create_delivery.py       # Create new delivery with virtual env
│  ├─ pdf_to_notebook_clean.py # Convert PDFs to notebooks
│  ├─ batch_clean_processor.py # Batch convert all PDFs
│  ├─ setup_school_structure.py
│  └─ cleanup_old_structure.py
│
├─ base_venv.lock.txt          # Locked environment dependencies
├─ repository_usage_guide.md   # (This file)
├─ requirements.txt
├─ pyproject.toml
└─ README.md
```

---

## 🛠️ 3. Scripts & Automation

### 📄 PDF to Notebook Conversion

**Convert PDF assignments and tasks to interactive Jupyter notebooks:**

```bash
# Interactive mode - select PDFs manually
python scripts/pdf_to_notebook_interactive.py

# Batch mode - process all PDFs automatically  
python scripts/batch_clean_processor.py
```

**Features:**
- 🎯 Extracts exercises from Norwegian PDFs (Oppgave, Øvelse)
- 🧹 Clean output without source references
- 📁 Organized by exercise type (OOP, functions, file handling, etc.)
- 🔄 Overwrite protection for existing notebooks

**Workflow:**
1. Place PDFs in `docs/school-documents/assignments/` or `/tasks/`
2. Run conversion script
3. Find generated notebooks in `notebooks/school-documents/`

### 🚀 Delivery Creation

**Create new delivery projects with isolated environments:**

```bash
python scripts/create_delivery.py
```

**Features:**
- 🏗️ Interactive semester and name selection
- 🐍 Automatic virtual environment creation
- 📚 Jupyter kernel registration
- 🛠️ Development tools pre-installed (pytest, black, flake8, etc.)

### 🧹 Maintenance Scripts

```bash
# Initialize complete folder structure
python scripts/setup_school_structure.py

# Clean up deprecated folders and files
python scripts/cleanup_old_structure.py
```

---

## 🧠 4. Working with Deliveries

Each **delivery** (assignment) is fully self-contained. To start a new delivery:

### 🧩 Step-by-Step (Manual)

1. Navigate to your semester folder:

```bash
   cd deliveries/semester_1
```

2. Copy the delivery template:

```bash
   cp -r ../../templates/delivery_template delivery_3
```

3. Create and activate its environment:

```bash
   cd delivery_3
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r ../../../../base_venv.lock.txt
```

4. Start working in `main.py`, `src/`, and `tests/` as usual.

### ⚡ Step-by-Step (Automated)

```bash
python scripts/create_delivery.py
```

Every delivery runs **independently** — no global package contamination.

---

## 📓 5. Using Notebooks

Your `notebooks/` folder is your **learning hub**. It holds lessons, live sessions, and experimental code notebooks.

### Common Notebook Areas

| Folder               | Description                                 |
|----------------------|---------------------------------------------|
| `lessons/`           | Organized theory notebooks for each topic   |
| `livesessions/`      | In-class examples and problem-solving       |
| `task_help_lessons/` | Reference notebooks for common issues       |
| `school-documents/`  | **Auto-generated from PDF assignments**     |
| `docs/`              | Internal reference and setup notebooks      |
| `index.ipynb`        | Overview dashboard with links and summaries |

### Launching JupyterLab

```bash
   jupyter lab
```

Or open notebooks directly in **PyCharm Professional** with your `.venv` interpreter.

### Export Notebook as PDF

```bash
   jupyter nbconvert <filename>.ipynb --to pdf
```

---

## ⚙️ 6. Maintenance Tasks

### 🔁 Update Dependencies

When you add or update packages:

```bash
   pip freeze > base_venv.lock.txt
```

Commit this file to version control.

### 🧱 Rebuild `.venv`

If the base environment breaks or becomes outdated:

```bash
   Remove-Item -Recurse -Force .venv
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install -r base_venv.lock.txt
```

### 🧩 Recreate Folder Structure

To ensure all directories exist (safe to re-run):

```bash
   python scripts/setup_school_structure.py
```

### 🧹 Clean Old Directories

Removes deprecated folders:

```bash
   python scripts/cleanup_old_structure.py
```

---

## 🧾 7. Git & Version Control Practices

| Task                      | Recommended Command                                   |
|---------------------------|-------------------------------------------------------|
| Stage and commit all work | `git add . && git commit -m "Add delivery_2 + notes"` |
| Push to GitHub            | `git push origin main`                                |
| Revert a commit           | `git reset --hard <commit-id>`                        |
| View commit history       | `git log --oneline`                                   |

### Important:

- **Do not** commit `.venv/` or `venv/` folders.
- Always commit your `base_venv.lock.txt` file after dependency changes.
- Keep commits focused and descriptive.

---

## 🧩 8. Naming & Style Conventions

| Type            | Convention                     | Example                          |
|-----------------|--------------------------------|----------------------------------|
| Python Files    | snake_case                     | `data_parser.py`                 |
| Folders         | lowercase                      | `src/`, `tests/`, `utils/`       |
| Notebooks       | Capitalized with emoji context | `📘 Loops and Functions.ipynb`   |
| Commit Messages | Descriptive, short             | `Fix database connector timeout` |
| Deliveries      | Sequential                     | `delivery_1`, `delivery_2`       |

### Code Quality Tools

- `black` for formatting
- `flake8` for linting
- `isort` for import sorting
- `pytest` for testing

Example:

```bash
   black .
   flake8 .
   isort .
   pytest
```

---

## 📦 9. Submissions and Backups

Before submission (e.g., via Moodle or GitHub Classroom):

1. Deactivate and remove your `venv/` inside the delivery.
2. Compress the folder:

```bash
   Compress-Archive -Path delivery_1 -DestinationPath delivery_1.zip
```

3. Upload the `.zip` file.

Keep backups using GitHub or OneDrive.

---

## 🔬 10. Advanced Usage

- Store datasets inside `data/` within each delivery folder.
- Create shared utility functions in `notebooks/utils/`.
- Use relative imports for clarity in shared notebooks.
- For team projects, branch per assignment:

```bash
  git checkout -b feature/delivery_3
```

### PDF Assignment Workflow

1. **Receive PDF assignment** → Save to `docs/school-documents/assignments/`
2. **Convert to notebook** → Run `pdf_to_notebook_clean.py`
3. **Work on exercises** → Open generated notebook in `notebooks/school-documents/`
4. **Submit delivery** → Use `create_delivery.py` for final project

---

## 🧑‍🏫 11. Educational License & Usage

This project operates under a **JetBrains Educational License** (valid through August 17, 2026). Intended solely for coursework and academic development under **Gokstad Akademiet** curriculum.

---

## ✅ 12. Summary

| Component            | Purpose                                 |
|----------------------|-----------------------------------------|
| `deliveries/`        | Assignments & semester projects         |
| `notebooks/`         | Lessons, experiments, and documentation |
| `scripts/`           | **Setup, automation & conversion**      |
| `templates/`         | Ready-made project skeletons            |
| `base_venv.lock.txt` | Locked environment reproducibility      |


### New Automation Features:
- 🎯 **PDF to Notebook Conversion** - Turn assignments into interactive exercises
- 🚀 **Delivery Creation** - Automated project setup with virtual environments  
- 🔄 **Batch Processing** - Convert multiple PDFs at once
- 🧹 **Maintenance Scripts** - Keep repository organized and clean

---

## 🧑‍💻 Author

**Christopher Tønnesland** 🎓 Student Developer @ Gokstad Akademiet 🛠️ Built for learning, growth, and clean code discipline 📦 [GitHub](https://github.com/chris-web-dev) • 🌐 [LinkedIn](https://www.linkedin.com/in/christophertonnesland/)

---

> _"A clean repo is a clear mind — and both are essential to good engineering."_ — **CT / Gokstad Akademiet**

