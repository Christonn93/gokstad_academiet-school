# 🧰 Environment Setup Guide (Docker Edition)

[![Docker](https://img.shields.io/badge/Docker-Desktop-blue?logo=docker)](https://www.docker.com/)
[![Python](https://img.shields.io/badge/Python-3.13-blue.svg?logo=python)](https://www.python.org/)
[![JupyterLab](https://img.shields.io/badge/JupyterLab-Ready-orange.svg?logo=jupyter)](https://jupyter.org/)

---

## 🧭 Step-by-Step Setup

### 1️⃣ Install Prerequisites
- **Docker Desktop** (latest)
- **Python 3.13+** (for local scripts)
- **Git** (for repo management)
- *(optional)* PyCharm Pro or VS Code with Docker extension

---

### 2️⃣ Clone the Repository
```bash
git clone https://github.com/chris-web-dev/gokstad_academiet-school.git
cd gokstad_academiet-school/docker
````

---

### 3️⃣ Start the Environment

```bash
docker compose up -d
```

This spins up:

* `ga-mysql-2025` (MySQL DB)
* `ga-adminer` (DB UI)
* `ga-jupyter` (JupyterLab dashboard)

---

### 4️⃣ Access the Tools

| Service       | URL                                            | Description                   |
|---------------|------------------------------------------------|-------------------------------|
| 🧠 JupyterLab | [http://localhost:8888](http://localhost:8888) | Opens `notebooks/index.ipynb` |
| 💾 Adminer    | [http://localhost:8080](http://localhost:8080) | Visual DB browser             |
| 🐬 MySQL      | Port 3306                                      | Containerized DB engine       |

---

### 5️⃣ Stop or Rebuild

```bash
docker compose down         # Stop all
docker compose build --no-cache  # Rebuild clean
```

---

### 6️⃣ Verify Dashboard Works

In JupyterLab:

* Open `notebooks/index.ipynb`
* Try creating a new delivery or converting a PDF
* You should see confirmation messages in the notebook output

---

### 7️⃣ (Optional) Local Development without Docker

If you need to run scripts locally:

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

Then you can run:

```bash
python scripts/school_manager.py new 1 1
```

---

### 8️⃣ Troubleshooting

| Issue                        | Fix                                                              |
|------------------------------|------------------------------------------------------------------|
| Port 8080/8888 busy          | Edit `.env.docker` to change `ADMINER_PORT` or `JUPYTER_PORT`    |
| Jupyter doesn’t load widgets | Run `pip install ipywidgets jupyterlab_widgets` inside container |
| Volume permission errors     | Reset Docker Desktop → `docker system prune -a` (last resort)    |

---

## ✅ Quick Test Checklist

| Check                     | Expected             |
|---------------------------|----------------------|
| Docker running            | ✅ yes                |
| Services up (`docker ps`) | ✅ shows 3 containers |
| Dashboard loads           | ✅ yes                |
| Adminer accessible        | ✅ yes                |
| Create delivery works     | ✅ new folder appears |

---

**Author:** Christopher Tønnesland
Gokstad Akademiet • JetBrains Educational License (2025–2026)

> *“Spin up once, learn continuously.”* — **CT**