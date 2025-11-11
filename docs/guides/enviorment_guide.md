## 🧰 Environment Setup Guide

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg?logo=python&logoColor=white)](https://www.python.org/) [![Jupyter](https://img.shields.io/badge/Jupyter-Interactive-orange.svg?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![JetBrains Educational Pack](https://img.shields.io/badge/JetBrains-Educational%20License-000000.svg?logo=jetbrains&logoColor=white)](https://www.jetbrains.com/community/education/)
[![Gokstad Akademiet](https://img.shields.io/badge/Gokstad-Akademiet-0072ff.svg)](https://gokstad.no/) [![Author](https://img.shields.io/badge/Made%20by-Christopher%20Tønnesland-red)](https://github.com/chris-web-dev)

---

**← Back to [Main README](../../README.md)**

Step-by-step guide to configure your development environment properly.

---

## ✅ Pre-Flight Checklist

- [ ] Python 3.13 installed
- [ ] Git installed and configured
- [ ] PyCharm Professional (with educational license)
- [ ] Basic terminal/command line familiarity

---

## ⚙️ Step 1 — Python Version Check

```bash
python --version
```

**Expected:** `Python 3.13.x`

**PyCharm Setup:**
- Settings → Project → Python Interpreter
- Select: `.venv\Scripts\python.exe`

---

## 🐍 Step 2 — Virtual Environment Verification

```python
import sys, os

print("Python executable:", sys.executable)
print("Virtual environment active:", os.getenv('VIRTUAL_ENV') is not None)
```

**If inactive:**
```bash
.\.venv\Scripts\activate
```

---

## 📦 Step 3 — Package Installation Check

```bash
pip list
```

**Required Tools:**
- `black`, `flake8`, `pytest`, `isort`
- `jupyterlab`, `notebook`
- `watchdog`, `nbformat`

**Missing packages:**
```bash
pip install -r base_venv.lock.txt
```

---

## 🔧 Step 4 — Environment Rebuild (If Needed)

**Complete reset:**
```bash
Remove-Item -Recurse -Force .venv
python -m venv .venv
.\.venv\Scripts\activate
pip install -r base_venv.lock.txt
```

---

## 🚀 Step 5 — JupyterLab Test

```bash
jupyter lab
```

**Expected:** Browser opens with JupyterLab interface

**Troubleshooting:**
```bash
pip install --upgrade jupyterlab
```

---

## 🧪 Step 6 — Basic Functionality Test

```python
import math

def test_environment():
    radius = 5
    area = math.pi * radius**2
    print(f"✅ Circle area with radius {radius} is {area:.2f}")
    return area > 0

test_environment()
```

---

## 🛠️ Step 7 — Development Tools Verification

```bash
black --version
flake8 --version  
pytest --version
isort --version
```

**All should show version numbers without errors**

---

## 📁 Step 8 — Folder Structure Validation

```python
import os

required_folders = ["deliveries", "notebooks", "scripts", "templates", "guides"]
missing = [f for f in required_folders if not os.path.exists(f)]

if missing:
    print("❌ Missing folders:", missing)
    print("Run: python scripts/setup_school_structure.py")
else:
    print("✅ All required folders present")
```

---

## 🔗 Step 9 — Git Configuration

```bash
git status
git remote -v
```

**Setup if missing:**
```bash
git remote add origin https://github.com/your-username/gokstad_academiet-school.git
git push -u origin main
```

---

## 🧠 Step 10 — Delivery Environment Test

**Create test delivery:**
```bash
python scripts/create_delivery.py
```

**Follow prompts to create a delivery in semester_1**

**Verify isolation:**
```bash
cd deliveries/semester_1/delivery_1
.\venv\Scripts\activate
pip list
```

---

## ✅ Final Verification Checklist

| Check               | Command                                            | Expected           |
|---------------------|----------------------------------------------------|--------------------|
| Python Version      | `python --version`                                 | 3.13.x             |
| Virtual Environment | `import sys; print(sys.prefix != sys.base_prefix)` | True               |
| Jupyter             | `jupyter --version`                                | Version info       |
| Formatters          | `black --version`                                  | No errors          |
| Git                 | `git status`                                       | Clean or file list |

---

## 🚨 Common Issues & Solutions

**"Command not found" errors:**
- Reactivate virtual environment
- Check PATH configuration
- Reinstall packages

**Jupyter won't launch:**
```bash
pip install --upgrade jupyterlab notebook
```

**Permission errors:**
- Run terminal as administrator
- Check folder permissions

---

## 📚 Next Steps

- **[🧭 Repository Usage Guide](repository_usage_guide.md)** - Learn daily workflows
- **[🚀 PDF to Notebook Pipeline](gokstad_pdf_to_notebook_pipeline.md)** - Set up AI automation
- **[🤖 Gemini AI Setup](use_gemini.md)** - Configure AI capabilities

---

> _"Setup once, learn forever — automation is the best teacher."_ — **CT / Gokstad Akademiet**