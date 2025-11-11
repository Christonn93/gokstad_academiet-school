# 🎓 Gokstad Akademiet — School Repository

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg?logo=python&logoColor=white)](https://www.python.org/) [![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-orange.svg?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![License](https://img.shields.io/badge/License-Educational%20Use-lightgrey.svg)](https://www.jetbrains.com/community/education/)
[![JetBrains Educational Pack](https://img.shields.io/badge/JetBrains-Educational%20License-000000.svg?logo=jetbrains&logoColor=white)](https://www.jetbrains.com/community/education/)
[![Made with ❤️ by ChrisDev](https://img.shields.io/badge/Made%20with-%E2%9D%A4-red)](https://github.com/chris-web-dev)

---

Welcome to your **Gokstad Akademiet** learning environment — a structured, professional-grade repository designed for coursework, deliveries, lessons, and live coding sessions. It merges academic structure with real-world software development practices using **Jupyter**, **PyCharm**, and **modern Python tooling**.

---

## 📚 Documentation Guide

- **[🧭 Repository Usage Guide](docs/guides/repository_usage_guide.md)** - Complete workflow and automation guide
- **[🧰 Environment Setup Guide](docs/guides/enviorment_guide.md)** - Step-by-step environment configuration
- **[🚀 PDF to Notebook Pipeline](docs/guides/gokstad_pdf_to_notebook_pipeline.md)** - AI-powered PDF processing
- **[🤖 Gemini AI Setup](docs/guides/use_gemini.md)** - Gemini CLI installation and configuration

---

## 🚀 Quick Start

### 1. Clone & Setup
```bash
git clone https://github.com/christonn93/gokstad_academiet-school.git
cd gokstad_academiet-school
```

### 2. Initialize Base Environment
```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r base_venv.lock.txt
```

### 3. Launch Development Environment
```bash
jupyter lab
```

---

## ⚠️ Important: Environment Strategy

**The root `.venv` is locked and should NOT be used for delivery-specific packages!**

- **Root `.venv`**: Contains only development tools (Jupyter, formatters, testing)
- **Delivery `venv/`**: Each assignment has its own isolated environment
- **Install delivery-specific packages** only in their respective `venv/` folders

---

## 🧩 Repository Structure

```text
gokstad_academiet-school/
├─ .venv/                      # 🔒 LOCKED - Development tools only
├─ deliveries/                 # 🚀 Assignment projects (isolated envs)
├─ notebooks/                  # 📓 Interactive learning materials
├─ docs/                       # 📚 Documentation & PDF resources
├─ scripts/                    # ⚡ Automation & utilities
├─ templates/                  # 🎯 Project templates
├─ base_venv.lock.txt          # 🔒 Locked base dependencies
└─ README.md                   # 🏠 You are here
```

---

## 🎯 Core Features

### 🤖 AI-Powered Automation
- **PDF to Notebook Conversion** - Turn assignments into interactive notebooks
- **Gemini AI Integration** - Smart content analysis and summarization
- **Auto Delivery Creation** - Project setup with isolated environments

### 🛠️ Professional Tooling
- **Isolated Environments** - Each delivery runs in its own virtual environment
- **Code Quality Tools** - black, flake8, pytest, isort pre-configured
- **Jupyter Integration** - Seamless notebook development

### 📚 Organized Learning
- **Semester-based Structure** - Clear progression through coursework
- **Template-driven Workflow** - Consistent project setup
- **Documentation Hub** - Comprehensive guides and references

---

## 🚀 Getting Started

### For New Users
1. Read the **[🧭 Repository Usage Guide](docs/guides/repository_usage_guide.md)** first
2. Follow the **[🧰 Environment Setup Guide](docs/guides/setup_guide.md)**
3. Explore the **[🚀 PDF to Notebook Pipeline](docs/guides/gokstad_pdf_to_notebook_pipeline.md)**

### For Assignment Work
1. Use the PDF pipeline to convert assignments to notebooks
2. Create isolated delivery environments for each project
3. Maintain code quality with built-in tooling

---

## 🛠️ Quick Commands

| Task           | Command       |
|----------------|---------------|
| Format code    | `black .`     |
| Run tests      | `pytest`      |
| Lint project   | `flake8 .`    |
| Sort imports   | `isort .`     |
| Launch Jupyter | `jupyter lab` |

---

## 📖 Educational Context

This project uses a **JetBrains Educational License** (valid until **August 17, 2026**) and is intended for educational use at **Gokstad Akademiet**. It integrates modern software practices — versioning, environment management, testing, and clean documentation — into an academic workflow.

---

## 🧑‍💻 Author

**Christopher Tønnesland**  
JetBrains Educational License Holder  
📧 [LinkedIn](https://www.linkedin.com/in/christophertonnesland/)  
📦 [GitHub](https://github.com/chris-web-dev)

---

> _"Code neatly. Learn deeply. Deliver cleanly."_ — **CT / Gokstad Akademiet**