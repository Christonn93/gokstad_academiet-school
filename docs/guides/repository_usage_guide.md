# 🧭 Repository Usage Guide (Docker Edition)

[![Docker](https://img.shields.io/badge/Docker-Compose-blue?logo=docker)](https://www.docker.com/)
[![Jupyter](https://img.shields.io/badge/JupyterLab-Auto--Dashboard-orange.svg?logo=jupyter)](https://jupyter.org/)
[![Gokstad Akademiet](https://img.shields.io/badge/Gokstad-Akademiet-0072ff.svg)](https://gokstad.no/)
[![Made with ❤️ by ChrisDev](https://img.shields.io/badge/Made%20with-%E2%9D%A4-red)](https://github.com/chris-web-dev)

---

## 🎯 1. Philosophy

This repository runs **fully inside Docker** — no manual `.venv` juggling.

You get:

| Concept | Meaning |
|----------|----------|
| 🧱 Isolation | Each container has its own runtime (Jupyter, MySQL). |
| 🔁 Reproducibility | Every environment rebuilds identically from `docker/compose.yml`. |
| 🧠 Productivity | Auto-launch dashboard, one command setup. |

---

## ⚙️ 2. Starting the Environment

```bash
cd docker
docker compose up -d
````

| Service    | Port | Description                                       |
| ---------- | ---- | ------------------------------------------------- |
| JupyterLab | 8888 | Auto-loads `/notebooks/index.ipynb`               |
| Adminer    | 8080 | Visual DB interface                               |
| MySQL      | 3306 | Database engine (persistent volume `ga-vol-2025`) |

Stop everything:

```bash
docker compose down
```

---

## 🧩 3. PDF → Notebook Conversion

Upload any school PDF into:

```
docs/school-documents/tasks/ or docs/school-documents/assignments/
```

Then run:

```bash
python scripts/school_manager.py pdf docs/school-documents/tasks/Week_05.pdf --category tasks
```

The script creates:

```
notebooks/tasks/Week_05.ipynb
```

---

## 📦 4. Creating a New Delivery

From Jupyter **Dashboard** or CLI:

```bash
python scripts/school_manager.py new 2 1
```

Creates:

```
deliveries/semester_2/delivery_1/
```

based on `templates/delivery-template`.

---

## 🧰 5. Database & UI Access

* **Adminer:** [http://localhost:8080](http://localhost:8080)

  * Server: `db`
  * Username: `root`
  * Password: `root`
* **MySQL CLI inside container:**

  ```bash
  docker exec -it ga-mysql-2025 mysql -u root -p
  ```

---

## 🧪 6. Maintenance

| Task                   | Command                                              |
|------------------------|------------------------------------------------------|
| View logs              | `docker compose logs -f`                             |
| Rebuild Jupyter image  | `docker compose build --no-cache jupyter`            |
| Update lockfile        | `pip freeze > base_venv.lock.txt` (inside container) |
| Export notebook to PDF | `jupyter nbconvert notebook.ipynb --to pdf`          |

---

## 🧱 7. Folder Conventions

| Path          | Purpose                       |
|---------------|-------------------------------|
| `deliveries/` | All semester assignments      |
| `notebooks/`  | Interactive lessons & outputs |
| `docs/`       | PDF sources & documentation   |
| `templates/`  | Delivery project blueprint    |
| `scripts/`    | Automation utilities          |
| `docker/`     | Container setup               |

---

## 🧑‍💻 Author

**Christopher Tønnesland**
JetBrains Educational License • Gokstad Akademiet 2025
📦 [GitHub](https://github.com/chris-web-dev)
