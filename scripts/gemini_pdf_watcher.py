import subprocess
import time
import threading
from pathlib import Path
import nbformat as nbf
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import shutil
import os
import sys
import re

# === Force UTF-8 globally ===
if sys.platform.startswith("win"):
    os.environ["PYTHONIOENCODING"] = "utf-8"

# === Paths ===
BASE_DIR = Path(__file__).resolve().parents[1]
DOCS_BASE = BASE_DIR / "docs" / "school-documents"
NOTEBOOKS_BASE = BASE_DIR / "notebooks" / "school-documents"

WATCH_PATHS = [
    DOCS_BASE / "assignments",
    DOCS_BASE / "tasks",
]

# Ensure notebook output folders exist
for path in WATCH_PATHS:
    target = NOTEBOOKS_BASE / path.name
    target.mkdir(parents=True, exist_ok=True)


# === Spinner for visual feedback ===
class Spinner:
    """Console spinner that runs in a background thread."""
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


# === Gemini Integration ===
def run_gemini(pdf_path: Path) -> str:
    """Run Gemini CLI to analyze PDF and return the output as Markdown text."""
    gemini_path = shutil.which("gemini")

    # If not found in PATH (common in venv), add global npm path
    if gemini_path is None:
        npm_bin = Path(os.getenv("APPDATA", "")) / "npm" / "gemini.cmd"
        if npm_bin.exists():
            gemini_path = str(npm_bin)
        else:
            raise FileNotFoundError(
                "Gemini CLI not found. Make sure it's installed via npm or specify its full path."
            )

    print(f"\n⚙️ Using Gemini CLI: {gemini_path}")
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
            encoding="utf-8",   # Force UTF-8 decoding
            errors="replace",
            check=True,
            cwd=str(pdf_path.parent),
        )

        output = result.stdout.strip() or "⚠️ Gemini returned no output."
        # Re-encode defensively in UTF-8
        output = output.encode("utf-8", "replace").decode("utf-8", "replace")
        return output

    except subprocess.CalledProcessError as e:
        print(f"\n❌ Gemini CLI failed: {e.stderr}")
        return f"Gemini error: {e.stderr}"

    finally:
        spinner.stop()
        print("\n✅ Gemini analysis completed.")


# === Notebook Conversion ===
def create_notebook_from_markdown(pdf_path: Path, markdown_text: str):
    """Convert Gemini output into a structured Jupyter notebook with smart sectioning."""
    notebook = nbf.v4.new_notebook()

    # --- Normalize line endings and spacing ---
    text = markdown_text.replace("\r", "").strip()

    # --- Define split markers ---
    # Handles Markdown headings and task structures (English/Norwegian)
    split_pattern = re.compile(
        r"(?=^##\s|^###\s|^Oppgave\s*\d+|^Del\s*\d+|^Task\s*\d+|^Part\s*\d+)",
        re.MULTILINE,
    )

    sections = split_pattern.split(text)
    cells = []

    # --- Handle intro / header ---
    first_section = sections[0].strip() if sections else ""
    if first_section:
        cells.append(
            nbf.v4.new_markdown_cell(f"# Analysis: {pdf_path.stem}\n\n{first_section}")
        )

    # --- Create one markdown cell per section ---
    for section in sections[1:]:
        section = section.strip()
        if not section:
            continue
        if not section.startswith("#"):
            section = "## " + section
        cells.append(nbf.v4.new_markdown_cell(section))

    # --- Add final editable code cell ---
    cells.append(nbf.v4.new_code_cell("# Add your own code analysis below:\n"))
    notebook["cells"] = cells

    # --- Write notebook safely in UTF-8 ---
    relative_path = pdf_path.relative_to(DOCS_BASE)
    output_path = NOTEBOOKS_BASE / relative_path.with_suffix(".ipynb")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        nbf.write(notebook, f)

    print(f"✅ Notebook created: {output_path.relative_to(BASE_DIR)}")

    # --- Verify file creation ---
    wait_for_file(output_path)
    print("📓 Notebook verified and ready.\n")


# === Waiting for Notebook  ===
def wait_for_file(file_path: Path, retries=10, delay=0.5):
    """Wait until a file exists and is accessible."""
    for _ in range(retries):
        if file_path.exists():
            return True
        print("⏳ Waiting for notebook file to appear...")
        time.sleep(delay)
    print("⚠️ Notebook file not found after waiting. Check logs.")
    return None


# === File Watcher ===
class PDFWatcher(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory or not event.src_path.lower().endswith(".pdf"):
            return

        pdf_path = Path(event.src_path)
        print(f"\n📄 Detected new PDF: {pdf_path.name}")

        markdown_output = run_gemini(pdf_path)
        create_notebook_from_markdown(pdf_path, markdown_output)

        print("🔁 Returning to watching mode...\n")


# === Starts watcher ===
def start_watcher():
    observer = Observer()
    handler = PDFWatcher()

    for path in WATCH_PATHS:
        observer.schedule(handler, str(path), recursive=False)
        print(f"👀 Watching: {path.relative_to(BASE_DIR)}")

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
