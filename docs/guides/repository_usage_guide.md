## 🧭 Repository Usage Guide

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg?logo=python&logoColor=white)](https://www.python.org/) [![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-orange.svg?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![JetBrains Educational Pack](https://img.shields.io/badge/JetBrains-Educational%20License-000000.svg?logo=jetbrains&logoColor=white)](https://www.jetbrains.com/community/education/)
[![Gokstad Akademiet](https://img.shields.io/badge/Gokstad-Akademiet-0072ff.svg)](https://gokstad.no/) [![Made with ❤️ by ChrisDev](https://img.shields.io/badge/Made%20with-%E2%9D%A4-red)](https://github.com/chris-web-dev)

---

**← Back to [Main README](../../README.md)**

This guide explains **how to use**, **maintain**, and **extend** your repository — covering everything from setup, isolation, updates, and submissions.

---

## 🎯 Repository Philosophy

| Principle              | Description                                           |
|------------------------|-------------------------------------------------------|
| 🧩 **Isolation**       | Each delivery runs in its **own virtual environment** |
| 🧪 **Reproducibility** | Locked dependencies ensure consistent results         |
| 📖 **Transparency**    | All work is visible and reproducible                  |

---

## 📂 Folder Structure Deep Dive

### Core Directories
- **`deliveries/`** - Semester-based assignments with isolated environments
- **`notebooks/`** - Interactive learning materials and auto-generated content  
- **`scripts/`** - Automation utilities and PDF processing
- **`docs/`** - Documentation and original PDF resources

### Environment Strategy
```text
.venv/                    # 🔒 LOCKED - Development tools only
deliveries/semester_1/
  └── delivery_1/
      └── venv/          # ✅ Project-specific packages go here
```

---

## 🛠️ Automation Scripts

### 📄 PDF to Notebook Conversion
```bash
# Interactive mode - select PDFs manually
python scripts/pdf_to_notebook_interactive.py

# Batch mode - process all PDFs automatically  
python scripts/batch_clean_processor.py
```

**Workflow:**
1. Place PDFs in `docs/school-documents/assignments/` or `/tasks/`
2. Run conversion script
3. Find generated notebooks in `notebooks/school-documents/`

### 🚀 Delivery Creation
```bash
python scripts/create_delivery.py
```

**Features:**
- Interactive semester and name selection
- Automatic virtual environment creation  
- Jupyter kernel registration
- Development tools pre-installed

---

## 🧠 Working with Deliveries

### Manual Setup
```bash
cd deliveries/semester_1
cp -r ../../templates/delivery_template delivery_3
cd delivery_3
python -m venv venv
.\venv\Scripts\activate
pip install -r ../../../../base_venv.lock.txt
```

### Automated Setup
```bash
python scripts/create_delivery.py
```

**⚠️ Important:** Install delivery-specific packages only in the delivery's `venv/`

---

## 📓 Notebooks Organization

| Folder              | Purpose                      |
|---------------------|------------------------------|
| `lessons/`          | Organized theory notebooks   |
| `live-sessions/`    | In-class examples            |
| `school-documents/` | **Auto-generated from PDFs** |
| `utils/`            | Shared utilities and helpers |

---

## ⚙️ Maintenance

### Update Dependencies
```bash
pip freeze > base_venv.lock.txt
```

### Rebuild Environment
```bash
Remove-Item -Recurse -Force .venv
python -m venv .venv
.\venv\Scripts\activate  
pip install -r base_venv.lock.txt
```

### Restore Structure
```bash
python scripts/setup_school_structure.py
```

---

## 🧾 Code Quality

```bash
black .    # Formatting
flake8 .   # Linting  
isort .    # Import sorting
pytest     # Testing
```

---

## 📦 Submission Checklist

1. ✅ Tests passing
2. ✅ Code formatted and linted
3. ✅ Virtual environment deactivated
4. ✅ Delivery folder compressed
5. ✅ Documentation updated

---

**Next Steps:**
- **[🧰 Environment Setup Guide](enviorment_guide.md)** - Configure your development environment
- **[🚀 PDF to Notebook Pipeline](gokstad_pdf_to_notebook_pipeline.md)** - Learn about AI-powered PDF processing

---

> _"A clean repo is a clear mind — and both are essential to good engineering."_ — **CT / Gokstad Akademiet**