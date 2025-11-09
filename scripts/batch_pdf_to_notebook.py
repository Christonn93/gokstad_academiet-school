from scripts.pdf_to_notebook_interactive import CleanNotebookGenerator


def batch_process_clean(doc_type: str, overwrite: bool = False):
    """Batch process all PDFs in a folder (clean version)"""
    generator = CleanNotebookGenerator()
    generator.ensure_directories()

    pdfs = generator.get_available_pdfs(doc_type)

    if not pdfs:
        print(f"❌ No PDFs found in {doc_type}")
        return

    print(f"🔄 Batch processing {len(pdfs)} PDFs in {doc_type}...")

    successful = 0
    for pdf_path in pdfs:
        print(f"\n📖 Processing: {pdf_path.name}")

        exercises = generator.parse_pdf_exercises(pdf_path)

        if not exercises:
            print(f"❌ No exercises found in {pdf_path.name}")
            continue

        notebook_name = pdf_path.stem + '.ipynb'
        output_path = generator.notebook_targets[doc_type] / notebook_name

        if output_path.exists() and not overwrite:
            print(f"⏭️  Skipping (already exists): {notebook_name}")
            continue

        generator.generate_clean_notebook(exercises, output_path, pdf_path.name)
        successful += 1

    print(f"\n🎉 Batch processing complete: {successful}/{len(pdfs)} PDFs converted")


if __name__ == "__main__":
    # Example usage:
    # batch_process_clean('assignments', overwrite=False)
    # batch_process_clean('tasks', overwrite=True)
    pass