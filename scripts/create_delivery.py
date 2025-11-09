#!/usr/bin/env python3
"""
Delivery Creation Script for Gokstad Akademiet
Creates a new delivery from templates/delivery_template with a .venv,
upgrades pip, installs dependencies, and registers the venv as a Jupyter kernel.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path


def get_repository_root():
    """Find repository root."""
    current_path = Path(__file__).parent
    markers = ["deliveries", "templates", "pyproject.toml", "README.md"]
    for parent in [current_path] + list(current_path.parents):
        if any((parent / marker).exists() for marker in markers):
            return parent
    return Path.cwd()


def get_available_semesters():
    repo_root = get_repository_root()
    base_path = repo_root / "deliveries"
    if not base_path.exists():
        return []
    return sorted(p.name.replace("semester_", "") for p in base_path.iterdir() if p.is_dir())


def get_existing_deliveries(semester):
    repo_root = get_repository_root()
    semester_path = repo_root / "deliveries" / f"semester_{semester}"
    if not semester_path.exists():
        return []
    return sorted(p.name for p in semester_path.iterdir() if p.is_dir())


def get_user_input():
    repo_root = get_repository_root()
    print("Gokstad Akademiet - New Delivery Creator")
    print("=" * 50)
    print(f"Working in: {repo_root}")

    available_semesters = get_available_semesters()
    if available_semesters:
        print(f"Available semesters: {', '.join(available_semesters)}")

    semester = input("Enter semester number (1-4): ").strip()
    while semester not in ["1", "2", "3", "4"]:
        semester = input("Enter valid semester (1-4): ").strip()

    existing = get_existing_deliveries(semester)
    if existing:
        print(f"Existing deliveries in semester {semester}: {', '.join(existing)}")

    delivery_name = input("Enter delivery name (e.g. 'library_system'): ").strip().lower().replace(" ", "_")
    return semester, delivery_name


def copy_template(delivery_path):
    """Copy delivery_template into the new delivery."""
    repo_root = get_repository_root()
    template_dir = repo_root / "templates" / "delivery_template"

    if not template_dir.exists():
        print(f"Template not found at {template_dir}")
        sys.exit(1)

    shutil.copytree(template_dir, delivery_path)
    print(f"📦 Copied delivery template → {delivery_path}")


def update_pyproject(delivery_path, delivery_name, semester):
    """Update the pyproject.toml dynamically."""
    pyproject = delivery_path / "pyproject.toml"
    if not pyproject.exists():
        print("⚠️ pyproject.toml missing in template")
        return

    text = pyproject.read_text(encoding="utf-8")

    # Replace placeholders
    text = (
        text.replace("delivery_template", delivery_name)
        .replace("Delivery Template", f"{delivery_name.replace('_', ' ').title()} - Semester {semester}")
    )

    # Remove setuptools packaging metadata to avoid egg-info
    if "[tool.setuptools]" in text:
        text = text.split("[tool.setuptools]")[0] + "# setuptools disabled for this template\n"

    pyproject.write_text(text, encoding="utf-8")
    print("📝 Updated pyproject.toml")


def create_virtual_environment(delivery_path, delivery_name):
    """Create .venv, upgrade pip, install dependencies, and register kernel."""
    venv_path = delivery_path / ".venv"

    if venv_path.exists():
        shutil.rmtree(venv_path)

    print("🧱 Creating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", str(venv_path)], check=True)

    pip_path = venv_path / ("Scripts" if os.name == "nt" else "bin") / "pip"
    python_path = venv_path / ("Scripts" if os.name == "nt" else "bin") / "python"

    # 1️⃣ Upgrade pip
    print("⬆️ Upgrading pip...")
    subprocess.run([str(python_path), "-m", "pip", "install", "--upgrade", "pip"], check=True)

    # 2️⃣ Install development tools and Jupyter support
    print("📦 Installing dev tools + Jupyter kernel support...")
    subprocess.run(
        [str(pip_path), "install", "pytest", "black", "flake8", "isort", "ipykernel", "jupyterlab"],
        check=True
    )

    # 3️⃣ Register this venv as a Jupyter kernel
    print("🧠 Registering Jupyter kernel...")
    subprocess.run(
        [
            str(python_path),
            "-m", "ipykernel",
            "install",
            "--user",
            "--name", delivery_name,
            "--display-name", f"Gokstad - {delivery_name}"
        ],
        check=True
    )

    print("✅ Virtual environment ready and linked to Jupyter!")


def main():
    repo_root = get_repository_root()
    semester, delivery_name = get_user_input()

    semester_path = repo_root / "deliveries" / f"semester_{semester}"
    semester_path.mkdir(parents=True, exist_ok=True)

    delivery_path = semester_path / delivery_name
    if delivery_path.exists():
        print(f"Removing existing delivery at {delivery_path}")
        shutil.rmtree(delivery_path)

    copy_template(delivery_path)
    update_pyproject(delivery_path, delivery_name, semester)
    create_virtual_environment(delivery_path, delivery_name)

    print("\n🎓 Delivery created successfully!")
    print(f"Location: {delivery_path}")
    print("\nNext steps:")
    print(f"1. cd {delivery_path.relative_to(repo_root)}")
    print("2. source .venv/bin/activate  # or .venv\\Scripts\\activate on Windows")
    print("3. python src/main.py")


if __name__ == "__main__":
    main()
