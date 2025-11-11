## 🚀 Gokstad PDF to Notebook Pipeline

**← Back to [Main README](../../README.md)**

*Turn PDF assignments into interactive learning experiences with AI magic! ✨*

---

## 🌟 What This Solves

- **📄 PDF to 📓 Notebook** - Automatic conversion of assignments
- **🤖 AI-Powered Analysis** - Gemini summarizes and structures content  
- **⚡ Instant Setup** - Ready-to-code environments in seconds
- **🎯 Organized Output** - Clean, emoji-enhanced notebooks

---

## ⚡ Quick Start

### 1. Install Gemini CLI 🪄
```bash
npm install -g @google/gemini
gemini auth
gemini "Test response"  # Verify installation
```

### 2. Python Dependencies
```bash
pip install watchdog nbformat
```

### 3. Run the Watcher
```bash
python scripts/gemini_pdf_watcher.py
```

### 4. Add PDFs
Drag PDF files into:
- `docs/school-documents/assignments/` 
- `docs/school-documents/tasks/`

---

## 🎯 How It Works

### Automated Pipeline
```
📄 PDF Detected
  ↓
🧠 Gemini Analysis
  ↓  
📓 Structured Notebook
  ↓
🚀 Delivery Folder + venv
```

### Sample Output
```markdown
# 🎓 Calculus Assignment 3

**Generated:** 2024-01-15 14:30:00

---

## 🧩 Oppgave 1: Derivatives
Calculate the derivative of f(x) = x²...

## 💡 Hint: Chain Rule  
Remember to use the chain rule when...

⭐ **Reflection:**
Take a moment to review your solutions...
```

---

## 🛠️ Configuration

### Watched Folders
- `docs/school-documents/assignments/`
- `docs/school-documents/tasks/`

### Output Locations  
- Notebooks: `notebooks/school-documents/`
- Deliveries: `deliveries/semester_X/delivery_X/`

### Smart Features
- **Semester Detection** from folder names
- **Sequential Numbering** of deliveries  
- **Emoji Mapping** for content types
- **Virtual Environments** auto-created

---

## 🎪 Advanced Usage

### Batch Processing
```bash
python scripts/batch_pdf_to_notebook.py
```

### Manual Trigger
```bash
python scripts/pdf_to_notebook_interactive.py
```

### Custom Templates
Modify: `templates/delivery_template/`

---

## 🚨 Requirements & Notes

### Prerequisites
- **Gemini CLI** installed and authenticated
- **Google API Key** configured
- **Internet connection** for AI processing

### Environment Strategy
- **Root .venv** - Development tools only (locked)
- **Delivery venv/** - Project-specific packages
- **Isolation** - Each delivery is self-contained

---

## 🛠️ Troubleshooting

### "Gemini not found"
```bash
npm install -g @google/gemini
gemini auth
```

### No notebooks generated
- Check PDF is in watched folder
- Verify Gemini API key
- Check console for errors

### Encoding issues
- Script forces UTF-8 globally
- Check terminal supports UTF-8

---

## 📚 Learn More

- **[🤖 Gemini AI Setup](use_gemini.md)** - Detailed CLI configuration
- **[🧭 Repository Usage Guide](repository_usage_guide.md)** - Complete workflow
- **[🧰 Environment Setup Guide](enviorment_guide.md)** - Prerequisites

---

## 🎊 Ready to Automate?

1. ✅ Install Gemini CLI
2. ✅ Configure API key  
3. ✅ Start watcher
4. ✅ Drop PDFs
5. ✅ Watch the magic happen!

**Transform your assignment workflow with AI-powered automation! 🌟**

---

> _"Built with ✨ magic and 🧠 AI - because learning should be sparkly!"_