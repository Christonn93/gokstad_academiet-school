import subprocess
import webbrowser
import time
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DASHBOARD = BASE / "notebooks" / "index.ipynb"

def start_dashboard():
    """Start Jupyter Lab and open the dashboard automatically."""
    print("🚀 Starting Jupyter Lab…")
    proc = subprocess.Popen(["jupyter", "lab"], cwd=BASE)

    # Give Jupyter a few seconds to boot up
    time.sleep(3)

    if DASHBOARD.exists():
        webbrowser.open_new_tab(DASHBOARD.as_uri())
        print(f"✅ Opening dashboard → {DASHBOARD.relative_to(BASE)}")
    else:
        print("⚠️ Dashboard file not found — please generate it first!")

    return proc


if __name__ == "__main__":
    # Run directly from terminal
    start_dashboard()
