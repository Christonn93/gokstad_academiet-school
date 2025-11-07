# 🧰 Environment Setup Guide

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Interactive-orange.svg?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![JetBrains Educational Pack](https://img.shields.io/badge/JetBrains-Educational%20License-000000.svg?logo=jetbrains&logoColor=white)](https://www.jetbrains.com/community/education/)
[![Gokstad Akademiet](https://img.shields.io/badge/Gokstad-Akademiet-0072ff.svg)](https://gokstad.no/)
[![Author](https://img.shields.io/badge/Made%20by-Christopher%20Tønnesland-red)](https://github.com/chris-web-dev)

---

## 🎓 Purpose

This guide will help you:
- Verify your environment
- Rebuild `.venv`
- Install dependencies
- Test Jupyter integration
- Confirm everything is configured properly

> You can run this directly inside **JupyterLab** or **PyCharm Professional**.  
> Every cell is safe to execute — it performs checks, not destructive actions.

---

## ⚙️ Step 1 — Check Python Version

```bash
 python --version
````

Expected output:

```
Python 3.13.x
```

If not, ensure your PyCharm interpreter points to the project’s `.venv` under:

```
<project_root>\.venv\Scripts\python.exe
```

---

## 🧩 Step 2 — Verify Virtual Environment Activation

```python
import sys, os

print("Python executable:", sys.executable)
print("Is virtualenv active?", os.getenv('VIRTUAL_ENV') is not None)
```

If this returns `False`, activate manually:

```bash
  .\.venv\Scripts\activate
```

---

## 🧱 Step 3 — Check Installed Packages

```bash
    pip list | head -20
```

This should show your core tools:
`black`, `flake8`, `pytest`, `isort`, `jupyterlab`, etc.

---

## 📦 Step 4 — Rebuild the Environment (if needed)

If dependencies are missing or broken, rebuild cleanly:

```bash
  Remove-Item -Recurse -Force .venv
  python -m venv .venv
  .\.venv\Scripts\activate
  pip install -r base_venv.lock.txt
```

After reinstalling:

```bash
  pip list
```

---

## 🧠 Step 5 — Test JupyterLab Launch

```bash
  jupyter lab
```

You should see the JupyterLab interface open in your browser.
Close it when verified.

If not, reinstall Jupyter:

```bash
  pip install jupyterlab
```

---

## 🧪 Step 6 — Test Notebook Execution

Run this test cell to verify notebook code execution:

```python
    import math
    
    radius = 5
    area = math.pi * radius**2
    print(f"Circle area with radius {radius} is {area:.2f}")
```

Expected output:

```
Circle area with radius 5 is 78.54
```

---

## 🧩 Step 7 — Check Tools Availability

```bash
  black --version
  flake8 --version
  pytest --version
  isort --version
```

If any are missing:

```bash
  pip install black flake8 pytest isort
```

---

## 🔍 Step 8 — Run Formatting & Tests

Run all formatters and tests in the root or active delivery:

```bash
black .
flake8 .
isort .
pytest
```

This validates that your base `.venv` is fully configured.

---

## 🧹 Step 9 — Folder Structure Check

```python
import os

expected = ["deliveries", "notebooks", "scripts", "templates"]
missing = [f for f in expected if not os.path.exists(f)]
print("Missing folders:", missing if missing else "✅ All folders present")
```

If any folder is missing, you can restore it:

```bash
python scripts/setup_school_structure.py
```

---

## 💾 Step 10 — Lock Dependencies

After updating dependencies:

```bash
pip freeze > base_venv.lock.txt
```

Commit your new lock file:

```bash
git add base_venv.lock.txt
git commit -m "Update base dependencies"
git push
```

---

## 🧱 Step 11 — Quick PyCharm Integration Check

Inside PyCharm:

1. Go to **Settings → Project → Python Interpreter**
2. Ensure selected interpreter =
   `.venv\Scripts\python.exe`
3. Run a small test script (e.g., `print("Hello from PyCharm!")`)

---

## 🧭 Step 12 — Optional: Delivery Environment Setup

```bash
cd deliveries/semester_1/delivery_1
python -m venv venv
.\venv\Scripts\activate
pip install -r ../../../../base_venv.lock.txt
```

Verify isolation:

```bash
pip list
```

---

## 🧾 Step 13 — Check Git Configuration

```bash
git status
git remote -v
```

If not connected:

```bash
git remote add origin https://github.com/<your-username>/gokstad_academiet-school.git
git push -u origin main
```

---

## ✅ Final Verification Checklist

| Check                   | Expected Result       |
|-------------------------|-----------------------|
| Python 3.13             | ✅ Installed           |
| `.venv` active          | ✅ True                |
| Base packages installed | ✅ Present             |
| Jupyter works           | ✅ Opens               |
| Formatting tools run    | ✅ Success             |
| Git connected           | ✅ Upstream configured |

---

## 🧑‍💻 Author

**Christopher Tønnesland**
Gokstad Akademiet — 2025
JetBrains Educational License (valid until Aug 17, 2026)
[GitHub](https://github.com/chris-web-dev) • [LinkedIn](https://www.linkedin.com/in/christophertonnesland/)

---

> *"Setup once, learn forever — automation is the best teacher."*
> — **CT / Gokstad Akademiet**