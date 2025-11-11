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

# === ⚙️ Configuration & Paths ===
BASE_DIR = Path(__file__).resolve().parents[1]
DOCS_BASE = BASE_DIR / "guides" / "school-documents"
NOTEBOOKS_BASE = BASE_DIR / "notebooks" / "school-documents"
DELIVERIES_BASE = BASE_DIR / "deliveries"
TEMPLATE_DIR = BASE_DIR / "templates" / "delivery_template"

ASSIGNMENTS_DIR = DOCS_BASE / "assignments"
TASKS_DIR = DOCS_BASE / "tasks"

# Paths to watch and their corresponding notebook output dirs
WATCH_PATHS = {
    ASSIGNMENTS_DIR: NOTEBOOKS_BASE / ASSIGNMENTS_DIR.name,
    TASKS_DIR: NOTEBOOKS_BASE / TASKS_DIR.name,
}

# Shared icon map
SECTION_ICON_MAP = {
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

# Packages to install in the new delivery venv
VENV_DEV_PACKAGES = [
    "pytest",
    "black",
    "flake8",
    "isort",
    "ipykernel",
    "jupyterlab",
]


# === 📦 Utility Classes & Functions ===

class Spinner:
    """A simple CLI spinner."""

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


def wait_for_file(file_path: Path, retries=10, delay=0.5):
    """Waits for a file to exist on the filesystem."""
    for _ in range(retries):
        if file_path.exists():
            return True
        print("⏳ Waiting for notebook file to appear...")
        time.sleep(delay)
    print(f"⚠️ File not found after waiting: {file_path}")
    return None


def _find_gemini_cli() -> str:
    """Locates the Gemini CLI, checking PATH and common npm locations."""
    gemini_path = shutil.which("gemini")
    if gemini_path:
        return gemini_path

    if sys.platform.startswith("win"):
        npm_bin = Path(os.getenv("APPDATA", "")) / "npm" / "gemini.cmd"
        if npm_bin.exists():
            return str(npm_bin)

    raise FileNotFoundError("Gemini CLI not found in PATH or APPDATA/npm.")


def _apply_sparkle_to_markdown(text: str) -> str:
    """Applies icon-based formatting to a markdown string."""
    fancy_text = text
    for key, icon in SECTION_ICON_MAP.items():
        pattern = re.compile(
            fr"^###?\s*{key}", re.IGNORECASE | re.MULTILINE
        )
        fancy_text = pattern.sub(f"## {icon} {key}", fancy_text)

    # Add divider between sections for readability
    fancy_text = re.sub(r"(?<=\n)## ", "\n---\n\n## ", fancy_text)
    return fancy_text


# === 🤖 Gemini Integration ===
def run_gemini(pdf_path: Path) -> str:
    """Run Gemini CLI to analyze PDF and return Markdown text (with memes)."""
    try:
        gemini_path = _find_gemini_cli()
    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        return f"Error: {e}"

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
        stderr = e.stderr.encode("utf-8", "replace").decode("utf-8", "replace")
        print(f"\n❌ Gemini CLI failed: {stderr}")
        return f"Gemini error: {stderr}"
    finally:
        spinner.stop()
        print("\n✅ Gemini analysis completed. So far so god ☕")


# === 📓 Notebook Conversion ===
def create_notebook_from_markdown(pdf_path: Path, markdown_text: str):
    """Creates a Jupyter Notebook from the Gemini-generated markdown."""
    notebook = nbf.v4.new_notebook()
    text = markdown_text.replace("\r", "").strip()

    # Pattern to split the markdown text into logical sections
    split_pattern = re.compile(
        r"(?=^##\s|^###\s|^Oppgave\s*\d+|^Del\s*\d+|^Task\s*\d+|^Part\s*\d+)",
        re.MULTILINE,
    )
    sections = split_pattern.split(text)
    cells = []

    # --- Create Header Cell ---
    intro = sections[0].strip() if sections else ""
    title_icon = "🎓" if "arbeidskrav" in pdf_path.stem.lower() else "📘"
    header = (
        f"# {title_icon} {pdf_path.stem.replace('_', ' ').title()}\n"
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    )
    if intro:
        header += intro
    cells.append(nbf.v4.new_markdown_cell(header))

    # --- Create Section Cells ---
    for section in sections[1:]:
        section = section.strip()
        if not section:
            continue

        # Find the best icon for this section
        icon = "📄"  # Default icon
        for key, symbol in SECTION_ICON_MAP.items():
            if re.search(fr"^{key}\s*\d*", section, re.IGNORECASE):
                icon = symbol
                break

        formatted_section = f"---\n\n## {icon} {section.lstrip('#').strip()}\n"
        cells.append(nbf.v4.new_markdown_cell(formatted_section))

    # --- Create Outro Cells ---
    outro = (
        "⭐ **Reflection:**\n\n"
        "Review your solutions, test your understanding, and refactor where possible.\n\n"
        "_Generated automatically by the Gokstad PDF → Notebook pipeline._"
    )
    cells.append(nbf.v4.new_markdown_cell(outro))
    cells.append(nbf.v4.new_code_cell("# Add your code experiments below 👇\n"))
    notebook["cells"] = cells

    # --- Write Notebook File ---
    relative_path = pdf_path.relative_to(DOCS_BASE)
    output_path = NOTEBOOKS_BASE / relative_path.with_suffix(".ipynb")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        nbf.write(notebook, f)

    print(f"✨ Sparkly notebook created: {output_path.relative_to(BASE_DIR)}")
    wait_for_file(output_path)
    print("📓 Notebook verified and ready.\n")


# === 🚚 Delivery Auto-Creation ===

def _write_assignment_description(readme_path: Path, pdf_path: Path, delivery_name: str, semester: str,
                                  markdown_text: str):
    """Writes the assignment-description.md file for the new delivery."""
    print(f"🗒️  Adding assignment-description.md inside {delivery_name}")
    with open(readme_path, "w", encoding="utf-8") as f:
        title_icon = "🎓" if "arbeidskrav" in pdf_path.stem.lower() else "📘"
        f.write(f"# {title_icon} {delivery_name.title()} - Semester {semester}\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"**Source PDF:** `{pdf_path.name}`\n\n")
        f.write("## ✨ Gemini Summary\n\n")

        # Use the centralized "sparkle" function
        fancy_text = _apply_sparkle_to_markdown(markdown_text)

        # Trim and limit length
        short_text = fancy_text[:5000]
        f.write(short_text)
        if len(fancy_text) > 5000:
            f.write("\n\n*(Summary truncated for brevity)*\n")

        f.write("\n\n⭐ **Reflection:**\n")
        f.write("Review your work, validate your code, and make it shine. So far so god ☕\n")


def _update_pyproject(pyproject_path: Path, delivery_name: str, semester: str):
    """Updates the pyproject.toml file with the new delivery name."""
    if not pyproject_path.exists():
        print("⚠️ pyproject.toml not found in template. Skipping update.")
        return

    text = pyproject_path.read_text(encoding="utf-8")
    text = (
        text.replace("delivery_template", delivery_name)
        .replace("Delivery Template", f"{delivery_name.replace('_', ' ').title()} - Semester {semester}")
    )

    # Remove setuptools section if it exists, as it's not needed
    if "[tool.setuptools]" in text:
        text = text.split("[tool.setuptools]")[0] + "# setuptools disabled\n"

    pyproject_path.write_text(text, encoding="utf-8")
    print("📝 Updated pyproject.toml")


def _setup_delivery_venv(delivery_path: Path, delivery_name: str):
    """Creates a venv, installs packages, and registers the Jupyter kernel."""
    venv_path = delivery_path / ".venv"
    if venv_path.exists():
        print(f"Removing existing venv at {venv_path}")
        shutil.rmtree(venv_path)

    try:
        print("🧱 Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", str(venv_path)], check=True, capture_output=True)

        # Determine platform-specific paths
        bin_dir = "Scripts" if os.name == "nt" else "bin"
        pip_path = venv_path / bin_dir / "pip"
        python_path = venv_path / bin_dir / "python"

        print("⬆️ Upgrading pip...")
        subprocess.run([str(python_path), "-m", "pip", "install", "--upgrade", "pip"], check=True, capture_output=True)

        print(f"📦 Installing {len(VENV_DEV_PACKAGES)} dev packages...")
        subprocess.run(
            [str(pip_path), "install"] + VENV_DEV_PACKAGES,
            check=True, capture_output=True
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
            check=True, capture_output=True
        )
        print(f"✅ Delivery '{delivery_name}' ready at {delivery_path.relative_to(BASE_DIR)}")

    except subprocess.CalledProcessError as e:
        stderr = e.stderr.decode("utf-8", "replace")
        print(f"❌ Delivery setup failed: {stderr}")
    except Exception as e:
        print(f"❌ An unexpected error occurred during venv setup: {e}")


def auto_create_delivery_from_assignment(pdf_path: Path, markdown_text: str):
    """Scaffolds a new delivery project directory from a template."""
    print("🚀 Auto-creating new delivery from assignment...")

    # --- 1. Determine Paths ---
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

    # --- 2. Copy Template ---
    if not TEMPLATE_DIR.exists():
        print(f"❌ Template not found: {TEMPLATE_DIR}")
        return

    print(f"📦 Creating new delivery: {delivery_path}")
    shutil.copytree(TEMPLATE_DIR, delivery_path)

    # --- 3. Update pyproject.toml ---
    _update_pyproject(delivery_path / "pyproject.toml", delivery_name, semester)

    # --- 4. Write Assignment Description ---
    _write_assignment_description(
        readme_path=delivery_path / "assignment-description.md",
        pdf_path=pdf_path,
        delivery_name=delivery_name,
        semester=semester,
        markdown_text=markdown_text
    )

    # --- 5. Setup Venv and Kernel ---
    _setup_delivery_venv(delivery_path, delivery_name)


# === 👁️ Watcher ===

class PDFWatcher(FileSystemEventHandler):
    """Watches for new PDFs and triggers the processing pipeline."""

    def __init__(self):
        super().__init__()
        self._processed = set()
        self._lock = threading.Lock()

    def on_created(self, event):
        if event.is_directory or not event.src_path.lower().endswith(".pdf"):
            return

        pdf_path = Path(event.src_path)

        # --- Prevent duplicate processing ---
        with self._lock:
            if pdf_path in self._processed:
                return
            # Add to processed set *before* starting
            self._processed.add(pdf_path)

        try:
            # --- 1. Run Gemini Analysis ---
            markdown_output = run_gemini(pdf_path)
            if "Gemini error" in markdown_output:
                return  # Stop processing if Gemini failed

            # --- 2. Create Notebook ---
            create_notebook_from_markdown(pdf_path, markdown_output)

            # --- 3. Create Delivery (if it's an assignment) ---
            # This logic is now correctly placed in the event handler
            if ASSIGNMENTS_DIR in pdf_path.parents:
                auto_create_delivery_from_assignment(pdf_path, markdown_output)

            print("✅ Pipeline finished.")
            print("🔁 Returning to watching mode...\n")

        except Exception as e:
            print(f"❌ An unexpected error occurred processing {pdf_path.name}: {e}")
            # Optionally remove from processed set to allow retry
            # with self._lock:
            #     if pdf_path in self._processed:
            #         self._processed.remove(pdf_path)


def start_watcher():
    """Initializes and starts the watchdog observer."""

    # Ensure all target notebook directories exist
    for source_path, target_path in WATCH_PATHS.items():
        target_path.mkdir(parents=True, exist_ok=True)

    observer = Observer()
    handler = PDFWatcher()

    for path in WATCH_PATHS.keys():
        observer.schedule(handler, str(path), recursive=True)
        print(f"👀 Watching (recursive): {path.relative_to(BASE_DIR)}")

    observer.start()
    try:
        while True:
            time.sleep(2)
    except KeyboardInterrupt:
        print("\n🛑 Watcher stopped by user.")
        observer.stop()
    observer.join()


if __name__ == "__main__":
    print("🚀 Starting Gemini PDF watcher...\n")
    start_watcher()