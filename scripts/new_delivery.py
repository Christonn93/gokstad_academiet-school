"""
new_delivery.py
────────────────────────────
Interactive script to create a new delivery structure.
Usage:
    python scripts/new_delivery.py
"""

import os
import shutil
from pathlib import Path

TEMPLATE_PATH = Path("templates/delivery_pyproject.toml")
BASE_PATH = Path("deliveries")

def main():
    print("🎓 Create a new delivery project")
    semester = input("Enter semester number (e.g. 1, 2, 3): ").strip()
    delivery = input("Enter delivery number (e.g. 1, 2, 3): ").strip()

    if not (semester.isdigit() and delivery.isdigit()):
        print("❌ Semester and delivery must be numbers.")
        return

    semester_dir = BASE_PATH / f"semester_{semester}"
    delivery_dir = semester_dir / f"delivery_{delivery}"

    if delivery_dir.exists():
        print(f"⚠️ Delivery already exists: {delivery_dir}")
        return

    # Create structure
    for subdir in ["src", "tests", "data"]:
        (delivery_dir / subdir).mkdir(parents=True, exist_ok=True)

    # Copy template pyproject
    if TEMPLATE_PATH.exists():
        shutil.copy(TEMPLATE_PATH, delivery_dir / "pyproject.toml")

    # Create main.py
    (delivery_dir / "main.py").write_text(
        f"'''\nDelivery {delivery} — Semester {semester}\n'''\n\n"
        f"def main():\n"
        f"    print('Running Delivery {delivery}, Semester {semester}')\n\n"
        f"if __name__ == '__main__':\n"
        f"    main()\n"
    )

    print(f"✅ Created new delivery at: {delivery_dir}")
    print("📦 Structure:")
    for root, dirs, files in os.walk(delivery_dir):
        level = root.replace(str(delivery_dir), '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}{Path(root).name}/")
        indent = ' ' * 2 * (level + 1)
        for f in files:
            print(f"{indent}{f}")

if __name__ == "__main__":
    main()
