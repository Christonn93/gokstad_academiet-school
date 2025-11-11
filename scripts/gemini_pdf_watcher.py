import subprocess
import time
import threading
import random
from pathlib import Path
import nbformat as nbf
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import shutil
import os
import sys
import re
from datetime import datetime

# === Force UTF-8 globally ===
if sys.platform.startswith("win"):
    os.environ["PYTHONIOENCODING"] = "utf-8"

# === Paths ===
BASE_DIR = Path(__file__).resolve().parents[1]
DOCS_BASE = BASE_DIR / "guides" / "school-documents"
NOTEBOOKS_BASE = BASE_DIR / "notebooks" / "school-documents"
DELIVERIES_BASE = BASE_DIR / "deliveries"

ASSIGNMENTS_DIR = DOCS_BASE / "assignments"
TASKS_DIR = DOCS_BASE / "tasks"

WATCH_PATHS = [ASSIGNMENTS_DIR, TASKS_DIR]

for path in WATCH_PATHS:
    target = NOTEBOOKS_BASE / path.name
    target.mkdir(parents=True, exist_ok=True)


# === Spinner ===
class Spinner:
    def __init__(self, message="Processing"):
        self._running = False
        self._thread = None
        self.message = message
        self.spinner_chars = "|/-\\"

    def start(self):
        self._running = True
        self._thread = threading.Thread(target=self._spin, daemon=True)
        self._thread.start()

    def _spin(self):
        i = 0
        while self._running:
            sys.stdout.write(f"\r{self.message} {self.spinner_chars[i % len(self.spinner_chars)]}")
            sys.stdout.flush()
            time.sleep(0.1)
            i += 1
        sys.stdout.write("\r" + " " * (len(self.message) + 4) + "\r")

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join()


# === Gemini Integration (fun version) ===
def run_gemini(pdf_path: Path) -> str:
    """Run Gemini CLI to analyze PDF and return Markdown text (with memes)."""
    gemini_path = shutil.which("gemini")
    if gemini_path is None:
        npm_bin = Path(os.getenv("APPDATA", "")) / "npm" / "gemini.cmd"
        if npm_bin.exists():
            gemini_path = str(npm_bin)
        else:
            raise FileNotFoundError("Gemini CLI not found in PATH.")

    # 🎭 Fun status lines
    loading_messages = [
        "☕ As Marcus says: Go grab a coffee and we will be back here later",
        "🧙‍♂️ Casting Summon Gemini CLI...",
        "📚 Translating PDF hieroglyphs into Markdown wisdom...",
        "💾 Compiling knowledge atoms, stand by...",
        "🎓 Greg: So far, so god? Let's find out..."
    ]

    print(f"\n📄 Detected new PDF: {pdf_path.name}")
    print(random.choice(loading_messages))
    print(f"⚙️ Using Gemini CLI: {gemini_path}")
    print(f"⚙️ Analyzing with Gemini: {pdf_path.name}")

    spinner = Spinner("🧠 Analyzing PDF with Gemini...")
    spinner.start()

    try:
        result = subprocess.run(
            [
                gemini_path,
                f"Summarize this PDF in markdown sections with clear headings and key takeaways: {pdf_path.name}",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=True,
            cwd=str(pdf_path.parent),
        )
        output = result.stdout.strip() or "⚠️ Gemini returned no output."
        output = output.encode("utf-8", "replace").decode("utf-8", "replace")
        return output
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Gemini CLI failed: {e.stderr}")
        return f"Gemini error: {e.stderr}"
    finally:
        spinner.stop()
        print("\n✅ Gemini analysis completed. So far so god ☕")


# === Notebook Conversion ===
def create_notebook_from_markdown(pdf_path: Path, markdown_text: str):
    notebook = nbf.v4.new_notebook()
    text = markdown_text.replace("\r", "").strip()

    split_pattern = re.compile(
        r"(?=^##\s|^###\s|^Oppgave\s*\d+|^Del\s*\d+|^Task\s*\d+|^Part\s*\d+)",
        re.MULTILINE,
    )
    sections = split_pattern.split(text)
    cells = []

    intro = sections[0].strip() if sections else ""
    title_icon = "🎓" if "arbeidskrav" in pdf_path.stem.lower() else "📘"
    header = (
        f"# {title_icon} {pdf_path.stem.replace('_', ' ').title()}\n"
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    )
    if intro:
        header += intro
    cells.append(nbf.v4.new_markdown_cell(header))

    icon_map = {
        "Oppgave": "🧩",
        "Del": "🧠",
        "Task": "💻",
        "Part": "📘",
        "Example": "✨",
        "Hint": "💡",
        "Database": "🗄️",
        "API": "🌐",
        "Frontend": "🎨",
        "Backend": "🧱",
    }

    for section in sections[1:]:
        section = section.strip()
        if not section:
            continue
        icon = "📄"
        for key, symbol in icon_map.items():
            if re.search(fr"^{key}\s*\d*", section, re.IGNORECASE):
                icon = symbol
                break
        formatted_section = f"---\n\n## {icon} {section.lstrip('#').strip()}\n"
        cells.append(nbf.v4.new_markdown_cell(formatted_section))

    outro = (
        "⭐ **Reflection:**\n\n"
        "Review your solutions, test your understanding, and refactor where possible.\n\n"
        "_Generated automatically by the Gokstad PDF → Notebook pipeline._"
    )
    cells.append(nbf.v4.new_markdown_cell(outro))
    cells.append(nbf.v4.new_code_cell("# Add your code experiments below 👇\n"))
    notebook["cells"] = cells

    relative_path = pdf_path.relative_to(DOCS_BASE)
    output_path = NOTEBOOKS_BASE / relative_path.with_suffix(".ipynb")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        nbf.write(notebook, f)

    print(f"✨ Sparkly notebook created: {output_path.relative_to(BASE_DIR)}")
    wait_for_file(output_path)
    print("📓 Notebook verified and ready.\n")

    if ASSIGNMENTS_DIR in pdf_path.parents:
        auto_create_delivery_from_assignment(pdf_path, markdown_text)


def wait_for_file(file_path: Path, retries=10, delay=0.5):
    for _ in range(retries):
        if file_path.exists():
            return True
        print("⏳ Waiting for notebook file to appear...")
        time.sleep(delay)
    print("⚠️ Notebook file not found after waiting. Check logs.")
    return None


# === Delivery Auto-Creation ===
def auto_create_delivery_from_assignment(pdf_path: Path, markdown_text: str):
    print("🚀 Auto-creating new delivery from assignment...")

    m = re.search(r"semester_(\d+)", str(pdf_path))
    semester = m.group(1) if m else "1"

    semester_path = DELIVERIES_BASE / f"semester_{semester}"
    semester_path.mkdir(parents=True, exist_ok=True)

    existing = sorted(
        p for p in semester_path.iterdir()
        if p.is_dir() and p.name.startswith("delivery_")
    )
    next_num = len(existing) + 1
    delivery_name = f"delivery_{next_num}"
    delivery_path = semester_path / delivery_name

    template_dir = BASE_DIR / "templates" / "delivery_template"
    if not template_dir.exists():
        print(f"❌ Template not found: {template_dir}")
        return

    print(f"📦 Creating new delivery: {delivery_path}")
    shutil.copytree(template_dir, delivery_path)

    pyproject = delivery_path / "pyproject.toml"
    if pyproject.exists():
        text = pyproject.read_text(encoding="utf-8")
        text = (
            text.replace("delivery_template", delivery_name)
            .replace("Delivery Template", f"{delivery_name.replace('_', ' ').title()} - Semester {semester}")
        )
        if "[tool.setuptools]" in text:
            text = text.split("[tool.setuptools]")[0] + "# setuptools disabled\n"
        pyproject.write_text(text, encoding="utf-8")
        print("📝 Updated pyproject.toml")

    # --- Write sparkly assignment-description.md ---
    readme_path = delivery_path / "assignment-description.md"
    with open(readme_path, "w", encoding="utf-8") as f:
        title_icon = "🎓" if "arbeidskrav" in pdf_path.stem.lower() else "📘"
        f.write(f"# {title_icon} {delivery_name.title()} - Semester {semester}\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"**Source PDF:** `{pdf_path.name}`\n\n")
        f.write("## ✨ Gemini Summary\n\n")

        # Sparkle-up section icons
        fancy_text = re.sub(r"^###?\s*Oppgave", "## 🧩 Oppgave", markdown_text, flags=re.MULTILINE)
        fancy_text = re.sub(r"^###?\s*Del", "## 🧠 Del", fancy_text, flags=re.MULTILINE)
        fancy_text = re.sub(r"^###?\s*Task", "## 💻 Task", fancy_text, flags=re.MULTILINE)
        fancy_text = re.sub(r"^###?\s*Part", "## 📘 Part", fancy_text, flags=re.MULTILINE)
        fancy_text = re.sub(r"^###?\s*Hint", "## 💡 Hint", fancy_text, flags=re.MULTILINE)
        fancy_text = re.sub(r"^###?\s*Example", "## ✨ Example", fancy_text, flags=re.MULTILINE)

        # Add divider between sections for readability
        fancy_text = re.sub(r"(?<=\n## )", "\n---\n\n", fancy_text)

        # Trim and limit length
        short_text = fancy_text[:5000]
        f.write(short_text)
        if len(fancy_text) > 5000:
            f.write("\n\n*(Summary truncated for brevity)*\n")

        f.write("\n\n⭐ **Reflection:**\n")
        f.write("Review your work, validate your code, and make it shine. So far so god ☕\n")
    print(f"🗒️  Added assignment-description.md inside {delivery_name}")

    venv_path = delivery_path / ".venv"
    if venv_path.exists():
        shutil.rmtree(venv_path)

    try:
        print("🧱 Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", str(venv_path)], check=True)

        pip_path = venv_path / ("Scripts" if os.name == "nt" else "bin") / "pip"
        python_path = venv_path / ("Scripts" if os.name == "nt" else "bin") / "python"

        print("⬆️ Upgrading pip...")
        subprocess.run([str(python_path), "-m", "pip", "install", "--upgrade", "pip"], check=True)

        print("📦 Installing dev + Jupyter...")
        subprocess.run(
            [str(pip_path), "install", "pytest", "black", "flake8", "isort", "ipykernel", "jupyterlab"],
            check=True,
        )

        print("🧠 Registering Jupyter kernel...")
        subprocess.run(
            [
                str(python_path),
                "-m", "ipykernel",
                "install",
                "--user",
                "--name", delivery_name,
                "--display-name", f"Gokstad - {delivery_name}",
            ],
            check=True,
        )
        print(f"✅ Delivery '{delivery_name}' ready at {delivery_path.relative_to(BASE_DIR)}")
    except subprocess.CalledProcessError as e:
        print(f"❌ Delivery setup failed: {e}")


# === Watcher ===
class PDFWatcher(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory or not event.src_path.lower().endswith(".pdf"):
            return
        pdf_path = Path(event.src_path)
        markdown_output = run_gemini(pdf_path)
        create_notebook_from_markdown(pdf_path, markdown_output)
        print("🔁 Returning to watching mode...\n")


def start_watcher():
    observer = Observer()
    handler = PDFWatcher()
    for path in WATCH_PATHS:
        observer.schedule(handler, str(path), recursive=True)
        print(f"👀 Watching (recursive): {path.relative_to(BASE_DIR)}")
    observer.start()
    try:
        while True:
            time.sleep(2)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()


if __name__ == "__main__":
    print("🚀 Starting Gemini PDF watcher...\n")
    start_watcher()
