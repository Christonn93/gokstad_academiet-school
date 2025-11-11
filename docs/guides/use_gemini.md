## ⚙️ Step 1 — Install Gemini CLI

The Gemini CLI allows you to access Google’s Gemini models directly from the terminal.

### Installation

**Windows (PowerShell or CMD):**
```bash
pip install -U google-generativeai
````

Then enable CLI usage:

```bash
python -m google.generativeai install-cli
```

After installation, test it:

```bash
gemini help
```

You should see the command usage list.

---

## 🔑 Step 2 — Set Your API Key

To use Gemini, you need a valid **Google API key** from [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey).

Once you have it, set it up globally:

**Windows (PowerShell):**

```bash
setx GEMINI_API_KEY "your_api_key_here"
```

**macOS/Linux (bash/zsh):**

```bash
export GEMINI_API_KEY="your_api_key_here"
```

Then verify:

```bash
gemini info
```

---

## 🧱 Step 3 — Install Python Dependencies

Make sure your virtual environment is active, then install the libraries used by the agent:

```bash
pip install watchdog PyMuPDF nbformat
```

---

## 🧠 Step 4 — How the Agent Works

Once running, the agent continuously watches for new PDFs:

1. Detects new `.pdf` files inside:

   * `docs/school-documents/assignments`
   * `docs/school-documents/tasks`
2. Extracts all text using **PyMuPDF**.
3. Sends it to Gemini via the CLI:

   ```bash
   gemini prompt gemini-1.5-pro --text "<prompt>"
   ```
4. Converts Gemini’s Markdown output into a **Jupyter Notebook (.ipynb)**.
5. Saves it under:

   * `notebooks/school-documents/assignments`
   * `notebooks/school-documents/tasks`

---

## ▶️ Step 5 — Running the Agent

From your project root in PyCharm or terminal:

```bash
.venv\Scripts\python.exe .\scripts\gemini_agent.py
```

The terminal will show:

```
👀 Gemini Agent started. Watching folders for new PDFs...

📂 Watching: C:\Users\Chris\PycharmProjects\gokstad_academiet-school\docs\school-documents\assignments
📂 Watching: C:\Users\Chris\PycharmProjects\gokstad_academiet-school\docs\school-documents\tasks
```

Then drop or save a `.pdf` into either folder.

---

## 🧾 Step 6 — Example Workflow

1. You download a new assignment PDF from the school portal.
2. Save it into:

   ```
   docs/school-documents/assignments/
   ```
3. The agent detects it, runs Gemini, and creates:

   ```
   notebooks/school-documents/assignments/assignment_1.ipynb
   ```
4. You can immediately open the notebook in Jupyter, VSCode, or PyCharm.

---

## 🧩 Step 7 — Optional Enhancements

You can extend the agent to:

* Process all existing PDFs at startup
* Add a **log file** under `/logs/`
* Support additional folders (e.g. `deliveries`)
* Include metadata in notebooks (title, timestamp, model used)

---

## ✅ Troubleshooting

| Problem                                       | Fix                                                                          |
|-----------------------------------------------|------------------------------------------------------------------------------|
| `ModuleNotFoundError: No module named 'fitz'` | Run `pip install PyMuPDF`                                                    |
| `gemini: command not found`                   | Run `python -m google.generativeai install-cli`                              |
| `Invalid API key`                             | Ensure `GEMINI_API_KEY` is set in environment                                |
| Notebook not generated                        | Check if the PDF contains extractable text (try re-saving as searchable PDF) |

---

## 🧠 Pro Tip

If you want to reprocess all existing PDFs manually, you can run:

```bash
python .\scripts\gemini_agent.py --batch
```

(Requires minor flag handling to be added.)

---

**Author:** ChrisDev Automation
**Version:** 1.0
**Last Updated:** {{ date }}
