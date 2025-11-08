import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # one level up from /scripts

REMOVE_FOLDERS = [
    "data",
    "docs",
    "lessons",
    "live-sessions",
    "models",
]

def remove_path(path: Path):
    if path.exists():
        if path.is_dir():
            shutil.rmtree(path)
            print(f"🧹 Removed directory: {path.relative_to(ROOT)}")
        else:
            path.unlink()
            print(f"🧹 Removed file: {path.relative_to(ROOT)}")
    else:
        print(f"⚠️ Skipped missing: {path.relative_to(ROOT)}")

def main():
    print("🚀 Cleaning up old project structure...\n")
    for folder in REMOVE_FOLDERS:
        remove_path(ROOT / folder)
    print("\n✅ Cleanup complete! Old structure removed successfully.")

if __name__ == "__main__":
    main()
