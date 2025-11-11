# GEMINI Project Analysis: Gokstad Akademiet School Repository

## Directory Overview

This repository is a structured environment for a student at **Gokstad Akademiet**. It is designed to manage coursework, assignments (deliveries), and notes using professional software development practices. The project is built around Python and Jupyter Notebooks, with a strong emphasis on isolated environments for each assignment to ensure reproducibility and avoid dependency conflicts.

The main directories are:
- `deliveries/`: Contains all graded assignments, organized by semester. Each assignment is a self-contained project with its own virtual environment.
- `notebooks/`: A hub for learning materials, including interactive lessons, notes from live coding sessions, and auto-generated notebooks from PDF assignments.
- `scripts/`: A collection of Python scripts to automate common setup and maintenance tasks.
- `templates/`: Contains the base template for creating new assignments (`deliveries`).
- `docs/`: Stores static documents, guides, and original PDF versions of assignments.

## Key Workflows & Usage

This repository is not a single application but a workspace for completing and organizing schoolwork.

### 1. Creating a New Assignment (Delivery)

The primary workflow is to create a new, isolated project for each assignment. This is done using a dedicated script.

**Command:**
```bash
python scripts/create_delivery.py
```

This interactive script will:
1.  Ask for the semester and delivery name.
2.  Copy the project structure from `templates/delivery_template`.
3.  Create a dedicated virtual environment (`.venv`) inside the new delivery folder.
4.  Install core development tools (`pytest`, `black`, `flake8`, `isort`) and register the environment as a Jupyter kernel.

### 2. Working on an Assignment

Once a delivery is created, you work within its specific folder:
- **Activate Environment:** `cd deliveries/semester_X/your_delivery_name` and then `.\.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (macOS/Linux).
- **Source Code:** The main application logic goes into the `src/` directory.
- **Tests:** Write tests in the `tests/` directory and run them with `pytest`.

### 3. Using Notebooks for Learning

The `notebooks/` directory is for interactive learning and experimentation. The `index.ipynb` file acts as a central dashboard. JupyterLab can be started from the project root after activating the base virtual environment (`.\.venv\Scripts\activate`).

**Command to start JupyterLab:**
```bash
jupyter lab
```

### 4. Code Quality and Formatting

The project is pre-configured with standard Python code quality tools. These can be run from within an active delivery's directory.

**Commands:**
- **Format code:** `black .`
- **Lint for errors:** `flake8 .`
- **Sort imports:** `isort .`

## Building and Running

Since each assignment is its own project, there is no single "build" command for the entire repository.

- **To run an assignment:** Navigate to its directory, activate its virtual environment, and run the main script (e.g., `python src/main.py`).
- **To run tests:** Navigate to an assignment's directory, activate its virtual environment, and run `pytest`.

## Development Conventions

- **Environment Isolation:** Every delivery in the `deliveries/` directory MUST have its own virtual environment. The `create_delivery.py` script handles this automatically.
- **Dependency Management:** The root `pyproject.toml` and `base_venv.lock.txt` are for the global/base environment (Jupyter, etc.). Each delivery manages its own dependencies within its own `pyproject.toml`.
- **Code Style:** Code is expected to be formatted with `black` and linted with `flake8`.
- **Structure:** The `setup_school_structure.py` script can be run to regenerate the standard folder structure if needed.
