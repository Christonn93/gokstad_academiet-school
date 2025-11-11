from pathlib import Path
import subprocess
from generate_dashboard import create_dashboard
from start_dashboard import start_dashboard
import sys

BASE = Path(__file__).resolve().parents[1]

def run_step(description, cmd):
    print(description)
    try:
        subprocess.run(cmd, cwd=BASE, check=True)
    except FileNotFoundError:
        print(f"⚠️ File not found: {cmd[-1]}")
    except subprocess.CalledProcessError as e:
        print(f"❌ Command failed: {cmd} ({e})")

def build_workspace():
    print("🏗️ Building your Gokstad Jupyter workspace...")

    # 1️⃣ Regenerate Markdown guides → notebooks
    md_script = BASE / "scripts" / "md_to_notebook.py"
    if md_script.exists():
        run_step("🪄 Converting Markdown guides to notebooks...", [sys.executable, str(md_script)])
    else:
        print(f"⚠️ Missing {md_script.name}, skipping guide conversion.")

    # 2️⃣ Rebuild dashboard
    print("🧭 Updating dashboard...")
    create_dashboard()

    # 3️⃣ Launch JupyterLab
    print("🚀 Launching JupyterLab...")
    start_dashboard()

if __name__ == "__main__":
    build_workspace()
