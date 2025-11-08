from pathlib import Path
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
NB = ROOT / "notebooks" / "index.ipynb"
NB.parent.mkdir(parents=True, exist_ok=True)

nb = nbf.v4.new_notebook()
nb["metadata"] = {
    "language_info": {"name": "python", "version": "3.13"},
    "kernelspec": {
        "display_name": "Python 3 (ipykernel)",
        "language": "python",
        "name": "python3",
    },
}

nb.cells.append(
    nbf.v4.new_markdown_cell(
        "# 🎓 Gokstad Akademiet Project Dashboard\n\n"
        "Welcome, Christopher! 👋  \n"
        "Use this dashboard to manage deliveries, parse PDFs, and monitor your environment.\n\n"
        "## 🚀 Actions"
    )
)

nb.cells.append(
    nbf.v4.new_code_cell(
        "\n".join(
            [
                "import ipywidgets as widgets",
                "from IPython.display import display, Markdown",
                "import subprocess, sys, os",
                "",
                "# --- Widgets ---",
                "semester = widgets.BoundedIntText(value=1, min=1, max=10, description='Semester:')",
                "delivery = widgets.BoundedIntText(value=1, min=1, max=20, description='Delivery:')",
                "btn_create = widgets.Button(description='📦 Create Delivery', button_style='success')",
                "",
                "pdf_path = widgets.Text(description='PDF Path:', placeholder='docs/school-documents/tasks/Week_05.pdf', layout=widgets.Layout(width='60%'))",
                "category = widgets.Dropdown(options=['tasks', 'deliveries'], description='Category:')",
                "btn_pdf = widgets.Button(description='📘 Convert PDF', button_style='info')",
                "",
                "output = widgets.Output()",
                "",
                "def run_cmd(cmd):",
                "    return subprocess.run(cmd, cwd=os.getcwd())",
                "",
                "def on_create_clicked(_):",
                "    output.clear_output()",
                "    with output:",
                "        print(f'\\n🚀 Creating delivery_{delivery.value} in semester_{semester.value}...\\n')",
                "    run_cmd([sys.executable, 'scripts/school_manager.py', 'new', str(semester.value), str(delivery.value)])",
                "",
                "def on_pdf_clicked(_):",
                "    output.clear_output()",
                "    if not pdf_path.value:",
                "        with output: print('❌ Please specify a PDF path.')",
                "        return",
                "    with output:",
                "        print(f'\\n📄 Converting {pdf_path.value} to notebook ({category.value})...\\n')",
                "    run_cmd([sys.executable, 'scripts/school_manager.py', 'pdf', pdf_path.value, '--category', category.value])",
                "",
                "btn_create.on_click(on_create_clicked)",
                "btn_pdf.on_click(on_pdf_clicked)",
                "",
                "display(widgets.VBox([",
                "    widgets.HBox([semester, delivery, btn_create]),",
                "    widgets.HBox([pdf_path, category, btn_pdf]),",
                "    output",
                "]))",
            ]
        )
    )
)

NB.write_text = lambda s, **_: NB.open("w", encoding="utf-8").write(s)  # tiny helper
NB.write_text(nbf.writes(nb))
print(f"✅ Dashboard (re)generated at: {NB}")
