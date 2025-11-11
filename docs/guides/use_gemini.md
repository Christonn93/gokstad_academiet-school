## ⚙️ Gemini AI Setup Guide

**← Back to [Main README](../../README.md)**

Complete setup guide for Google's Gemini CLI - the brain behind our PDF automation.

---

## 🎯 What You'll Get

- **Terminal access** to Gemini AI models
- **API integration** for PDF processing
- **Authentication** with Google services
- **Command-line tools** for automation

---

## 🔑 Step 1 — Get Google API Key

### 1. Visit Google AI Studio
[https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)

### 2. Create API Key
- Sign in with Google account
- Click "Create API Key" 
- Copy the generated key

### 3. Set Environment Variable

**Windows (PowerShell):**
```bash
setx GEMINI_API_KEY "your_actual_api_key_here"
```

**macOS/Linux:**
```bash
export GEMINI_API_KEY="your_actual_api_key_here"
# Add to ~/.bashrc or ~/.zshrc for permanence
```

**Verify:**
```bash
echo $GEMINI_API_KEY
```

---

## 🛠️ Step 2 — Install Gemini CLI

### Option A: Python Package (Recommended)
```bash
pip install -U google-generativeai
python -m google.generativeai install-cli
```

### Option B: Node.js Package
```bash
npm install -g @google/gemini
```

### Verify Installation
```bash
gemini --help
gemini info
```

---

## 🔐 Step 3 — Authentication

```bash
gemini auth
```

This will:
1. Open browser to Google authentication
2. Request necessary permissions
3. Store credentials locally

**Expected output:** `Authentication successful`

---

## 🧪 Step 4 — Test Configuration

### Basic Test
```bash
gemini "Explain quantum computing in simple terms"
```

### API Key Test
```bash
gemini info
```

### Model Availability
```bash
gemini models
```

---

## 📚 Step 5 — Python Integration

### Required Packages
```bash
pip install google-generativeai watchdog PyMuPDF nbformat
```

### Test Python Integration
```python
import google.generativeai as genai
import os

genai.configure(api_key=os.environ['GEMINI_API_KEY'])
model = genai.GenerativeModel('gemini-pro')
response = model.generate_content("Hello, world!")
print(response.text)
```

---

## 🔧 Integration with PDF Pipeline

### How the Agent Works
1. **Watches folders** for new PDFs
2. **Extracts text** using PyMuPDF
3. **Sends to Gemini** via CLI:
   ```bash
   gemini prompt gemini-1.5-pro --text "<cleaned_pdf_content>"
   ```
4. **Converts output** to Jupyter notebooks
5. **Stores results** in organized structure

### Folder Structure
```
docs/school-documents/
├── assignments/     # 👀 Watched
└── tasks/          # 👀 Watched

notebooks/school-documents/
├── assignments/    # 📓 Generated
└── tasks/         # 📓 Generated
```

---

## 🚀 Step 6 — Run the Pipeline

### Start Watcher
```bash
python scripts/gemini_pdf_watcher.py
```

### Expected Output
```
👀 Gemini Agent started. Watching folders for new PDFs...
📂 Watching: .../docs/school-documents/assignments
📂 Watching: .../docs/school-documents/tasks
```

### Test Workflow
1. Save PDF to watched folder
2. Watch automatic processing
3. Check `notebooks/school-documents/` for output

---

## 🛠️ Troubleshooting

### Common Issues

| Problem                     | Solution                                        |
|-----------------------------|-------------------------------------------------|
| `gemini: command not found` | Run `python -m google.generativeai install-cli` |
| `Invalid API key`           | Verify `GEMINI_API_KEY` environment variable    |
| Authentication errors       | Run `gemini auth` again                         |
| Module not found            | `pip install google-generativeai`               |

### Debug Steps
1. Verify API key: `echo $GEMINI_API_KEY`
2. Test Gemini: `gemini "Test message"`
3. Check Python: `python -c "import google.generativeai; print('OK')"`

### PDF-Specific Issues
- Ensure PDF contains extractable text (not scanned images)
- Try re-saving as searchable PDF
- Check file permissions

---

## 🔄 Advanced Configuration

### Batch Processing
```bash
python scripts/batch_pdf_to_notebook.py
```

### Custom Prompts
Edit the prompt in `gemini_pdf_watcher.py`:
```python
"Summarize this PDF in markdown sections with clear headings and key takeaways:"
```

### Model Selection
```bash
gemini prompt gemini-1.5-pro --text "Your content"
gemini prompt gemini-1.5-flash --text "Your content"
```

---

## 📖 Next Steps

- **[🚀 PDF to Notebook Pipeline](gokstad_pdf_to_notebook_pipeline.md)** - Learn automation features
- **[🧭 Repository Usage Guide](repository_usage_guide.md)** - Master the workflow
- **[🧰 Environment Setup Guide](enviorment_guide.md)** - Verify prerequisites

---

## ✅ Completion Checklist

- [ ] Google API key obtained and set
- [ ] Gemini CLI installed and authenticated
- [ ] Basic "hello world" test successful
- [ ] Environment variables configured
- [ ] Python integration verified

---

> _"AI should work for you, not the other way around."_ — **Automation Principle**