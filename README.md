# 🎓 Gokstad Akademiet — School Development Environment

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Docker Compose](https://img.shields.io/badge/Docker-Compose-blue?logo=docker&logoColor=white)](https://www.docker.com/)
[![Jupyter](https://img.shields.io/badge/JupyterLab-Interactive-orange.svg?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Adminer](https://img.shields.io/badge/Adminer-DB%20UI-009688.svg?logo=mysql&logoColor=white)](https://hub.docker.com/_/adminer)
[![JetBrains Educational Pack](https://img.shields.io/badge/JetBrains-Educational%20License-000000.svg?logo=jetbrains&logoColor=white)](https://www.jetbrains.com/community/education/)

---

## 🚀 Overview

This repository provides a **complete academic-grade development environment** for the *Gokstad Akademiet* curriculum.

It includes:

- 🐳 Dockerized **MySQL + Adminer** database stack  
- 📒 **JupyterLab** environment that auto-opens your dashboard notebook  
- 🧩 Script tools for managing deliveries and parsing school PDFs  
- 🎯 Fully reproducible setup with one command:  

```bash
    docker compose up -d
```

---

## 🧩 Folder Structure

```text
gokstad_academiet-school/
├─ docker/
│  ├─ compose.yml           # Defines MySQL, Adminer, and Jupyter services
│  ├─ Dockerfile            # Builds the Jupyter environment
│  ├─ start-jupyter         # Entry script for auto-loading dashboard
│  ├─ .env.docker           # Container configuration (ports, credentials)
│  └─ .dockerignore
│
├─ docs/
│  ├─ guides/
│  │  ├─ repository_usage_guide.md
│  │  └─ setup_guide.md
│  └─ school-documents/
│     ├─ assignments/
│     └─ tasks/
│
├─ notebooks/
│  ├─ index.ipynb           # Dashboard auto-loaded in JupyterLab
│  ├─ tasks/
│  ├─ deliveries/
│  └─ utils/
│
├─ deliveries/
│  ├─ semester_1/
│  │  ├─ delivery_1/
│  │  └─ delivery_2/
│  └─ semester_2/
│
├─ templates/               # Base delivery skeleton
├─ scripts/                 # Utility scripts (dashboard generation, PDF parsing)
├─ base_venv.lock.txt
├─ requirements.txt
├─ pyproject.toml
└─ README.md
```

---

## 🧱 Quick Start

```bash
cd docker
docker compose up -d
```

Then open:

* 🧠 **JupyterLab:** [http://localhost:8888/lab/tree/notebooks/index.ipynb](http://localhost:8888/lab/tree/notebooks/index.ipynb)
* 💾 **Adminer (DB UI):** [http://localhost:8080](http://localhost:8080)

---

## 🧰 Core Tools

| Component                        | Purpose                                        |
|----------------------------------|------------------------------------------------|
| `yngvemag/ga-mysql-db`           | Pre-configured MySQL server with course schema |
| `adminer`                        | Simple browser-based DB management UI          |
| `jupyter/minimal-notebook`       | Interactive notebooks, auto-loads dashboard    |
| `school_manager.py`              | PDF→Notebook converter + delivery generator    |
| `generate_dashboard_notebook.py` | Rebuilds your `index.ipynb` dashboard          |

---

## ⚙️ Developer Commands

| Task              | Command                           |
|-------------------|-----------------------------------|
| Build environment | `docker compose build`            |
| Start services    | `docker compose up -d`            |
| Stop all          | `docker compose down`             |
| Rebuild images    | `docker compose build --no-cache` |
| View logs         | `docker compose logs -f`          |

---

## 🧑‍💻 Author

**Christopher Tønnesland**
🎓 Gokstad Akademiet • JetBrains Educational License (valid until Aug 17 2026)
📦 [GitHub](https://github.com/chris-web-dev) • 🌐 [LinkedIn](https://www.linkedin.com/in/christophertonnesland/)

---

> *“Spin it up. Learn deeply. Deliver cleanly.”* — **CT / Gokstad Akademiet**
