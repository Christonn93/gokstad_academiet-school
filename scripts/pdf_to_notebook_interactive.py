import pdfplumber
import nbformat as nbf
from typing import List, Dict, Any
import re
from pathlib import Path


class CleanNotebookGenerator:
    def __init__(self):
        self.base_dir = Path(__file__).parent.parent
        self.pdf_sources = {
            'assignments': self.base_dir / 'guides' / 'school-documents' / 'assignments',
            'tasks': self.base_dir / 'guides' / 'school-documents' / 'tasks'
        }
        self.notebook_targets = {
            'assignments': self.base_dir / 'notebooks' / 'school-documents' / 'assignments',
            'tasks': self.base_dir / 'notebooks' / 'school-documents' / 'tasks'
        }

    def ensure_directories(self):
        """Ensure all required directories exist"""
        for target in self.notebook_targets.values():
            target.mkdir(parents=True, exist_ok=True)

    def get_available_pdfs(self, doc_type: str) -> List[Path]:
        """Get all PDF files from the specified document type folder"""
        source_dir = self.pdf_sources[doc_type]
        if not source_dir.exists():
            return []

        return list(source_dir.glob("*.pdf"))

    def display_pdf_selection(self, pdfs: List[Path]) -> Dict[int, Path]:
        """Display available PDFs and return selection mapping"""
        print(f"\n📁 Available PDFs:")
        print("-" * 50)

        pdf_mapping = {}
        for i, pdf_path in enumerate(pdfs, 1):
            pdf_mapping[i] = pdf_path
            print(f"{i}. {pdf_path.name}")

        print("-" * 50)
        return pdf_mapping

    def parse_pdf_exercises(self, pdf_path: Path) -> List[Dict[str, Any]]:
        """Parse a PDF and extract exercises (clean version)"""
        exercises = []

        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    text = page.extract_text()
                    if text:
                        page_exercises = self._extract_exercises_from_page(text)
                        exercises.extend(page_exercises)
        except Exception as e:
            print(f"❌ Error parsing {pdf_path.name}: {e}")

        return exercises

    def _extract_exercises_from_page(self, text: str) -> List[Dict[str, Any]]:
        """Extract exercises from text (clean version)"""
        exercises = []
        lines = text.split('\n')

        current_exercise = None
        exercise_number = 1

        for line in lines:
            line = line.strip()

            if self._is_exercise_start(line):
                if current_exercise:
                    exercises.append(current_exercise)
                    exercise_number += 1

                current_exercise = {
                    'number': exercise_number,
                    'description': line,
                    'type': self._classify_exercise(line),
                }
            elif current_exercise and line:
                # Only add meaningful content to description
                if not self._is_boilerplate_text(line):
                    current_exercise['description'] += ' ' + line

        if current_exercise:
            exercises.append(current_exercise)

        return exercises

    def _is_boilerplate_text(self, line: str) -> bool:
        """Filter out boilerplate text like 'Eksempel på bruk:'"""
        boilerplate_phrases = [
            'eksempel på bruk',
            'example usage',
            'hint:',
            'tips:',
            'for eksempel',
            'for example',
            'eksempel:',
            'example:'
        ]
        line_lower = line.lower()
        return any(phrase in line_lower for phrase in boilerplate_phrases)

    def _is_exercise_start(self, line: str) -> bool:
        """Check if line indicates start of an exercise"""
        patterns = [
            r'^Oppgave \d+:',  # "Oppgave 1:"
            r'^Øvelse \d+:',  # "Øvelse 1:"
            r'^\d+\.\s+[A-Z]',  # "1. Description" (starts with capital)
            r'^Lag en.*klasse',  # "Lag en Bok-klasse"
            r'^Skriv et.*program',  # "Skriv et program"
            r'^Lag et.*program',  # "Lag et program"
            r'^Bruk.*for å',  # "Bruk ... for å ..."
            r'^Definer.*funksjon',  # "Definer en funksjon"
        ]
        return any(re.search(pattern, line, re.IGNORECASE) for pattern in patterns)

    def _classify_exercise(self, description: str) -> str:
        """Classify exercise type"""
        desc_lower = description.lower()

        classification_map = {
            'oop': ['klasse', 'class', 'object', 'arv', 'inheritance', 'metode', 'attributt'],
            'functions': ['funksjon', 'function', 'definer'],
            'file_handling': ['fil', 'file', 'read', 'write', 'open', 'lese', 'skrive'],
            'web': ['flask', 'web', 'route', 'rute'],
            'lists': ['liste', 'list', 'array'],
            'conditional': ['if', 'hvis', 'conditional', 'betingelse'],
            'loops': ['for', 'lakke', 'loop', 'while', 'iterer'],
            'data_structures': ['dictionary', 'tuple', 'set', 'mengde'],
            'algorithms': ['sorter', 'søk', 'search', 'sort', 'algoritme'],
        }

        for ex_type, keywords in classification_map.items():
            if any(keyword in desc_lower for keyword in keywords):
                return ex_type

        return 'general'

    def generate_clean_notebook(self, exercises: List[Dict[str, Any]], output_path: Path, pdf_name: str):
        """Generate clean Jupyter notebook without source references"""
        nb = nbf.v4.new_notebook()
        cells = []

        # Clean header - just the PDF name
        notebook_title = pdf_name.replace('.pdf', '').replace('_', ' ').title()
        cells.append(nbf.v4.new_markdown_cell(f"# {notebook_title}"))

        # Add brief instruction
        cells.append(nbf.v4.new_markdown_cell(
            "Complete each exercise by writing your solution in the code cells below."
        ))

        # Group exercises by type for better organization
        exercises_by_type = {}
        for exercise in exercises:
            ex_type = exercise['type']
            if ex_type not in exercises_by_type:
                exercises_by_type[ex_type] = []
            exercises_by_type[ex_type].append(exercise)

        # Create clean sections
        for ex_type, type_exercises in exercises_by_type.items():
            if ex_type == 'general' and len(exercises_by_type) > 1:
                # Only show general section if there are other specific sections
                continue

            if len(exercises_by_type) > 1 and ex_type != 'general':
                section_title = f"## {ex_type.replace('_', ' ').title()}"
                cells.append(nbf.v4.new_markdown_cell(section_title))

            for exercise in type_exercises:
                cells.append(self._create_clean_description_cell(exercise))
                cells.append(self._create_clean_code_cell(exercise))

        # Handle case where all exercises are general
        if 'general' in exercises_by_type and len(exercises_by_type) == 1:
            for exercise in exercises_by_type['general']:
                cells.append(self._create_clean_description_cell(exercise))
                cells.append(self._create_clean_code_cell(exercise))

        nb.cells = cells

        # Write notebook
        with open(output_path, 'w', encoding='utf-8') as f:
            nbf.write(nb, f, version=4)
        print(f"✅ Generated: {output_path}")

    def _create_clean_description_cell(self, exercise: Dict[str, Any]) -> nbf.NotebookNode:
        """Create clean markdown cell - just the exercise description"""
        # Clean up the description - remove redundant prefixes
        description = exercise['description']

        # Remove common prefixes if they exist
        prefixes_to_remove = [
            r'^Oppgave \d+:\s*',
            r'^Øvelse \d+:\s*',
            r'^\d+\.\s*'
        ]

        for prefix in prefixes_to_remove:
            description = re.sub(prefix, '', description)

        content = f"### Exercise {exercise['number']}\n\n"
        content += f"{description.strip()}"
        return nbf.v4.new_markdown_cell(content)

    def _create_clean_code_cell(self, exercise: Dict[str, Any]) -> nbf.NotebookNode:
        """Create code cell with appropriate template"""
        templates = {
            'oop': '# Implement your class solution here\n\n',
            'functions': '# Implement your function here\n\n',
            'file_handling': '# Implement file handling solution here\n\n',
            'web': '# Implement Flask/web solution here\n\n',
            'lists': '# Implement list operations here\n\n',
            'conditional': '# Implement conditional statements here\n\n',
            'loops': '# Implement loop solution here\n\n',
            'data_structures': '# Implement data structure solution here\n\n',
            'algorithms': '# Implement algorithm solution here\n\n',
            'general': '# Implement your solution here\n\n'
        }

        template = templates.get(exercise['type'], '# Implement your solution here\n\n')
        return nbf.v4.new_code_cell(template)

    def run_interactive(self):
        """Run the interactive notebook generator"""
        print("🎓 Gokstad Akademiet - PDF to Notebook Generator")
        print("=" * 50)

        # Ensure directories exist
        self.ensure_directories()

        # Select document type
        print("\n📂 Select document type:")
        print("1. Assignments")
        print("2. Tasks")

        while True:
            try:
                doc_choice = input("\nEnter your choice (1 or 2): ").strip()
                if doc_choice in ['1', '2']:
                    doc_type = 'assignments' if doc_choice == '1' else 'tasks'
                    break
                else:
                    print("❌ Please enter 1 or 2")
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled")
                return

        # Get available PDFs
        pdfs = self.get_available_pdfs(doc_type)

        if not pdfs:
            print(f"\n❌ No PDF files found in {self.pdf_sources[doc_type]}")
            print(f"Please make sure your PDFs are in the correct folder.")
            return

        # Display PDF selection
        pdf_mapping = self.display_pdf_selection(pdfs)

        # Select PDFs
        print("\n🔍 Select PDFs to convert:")
        print("   - Enter comma-separated numbers (e.g., 1,3,5)")
        print("   - Or type 'all' to process all PDFs")

        selection_input = input("Enter your selection: ").strip()

        selected_pdfs = []
        if selection_input.lower() == 'all':
            selected_pdfs = list(pdf_mapping.values())
        else:
            try:
                selected_indices = [int(x.strip()) for x in selection_input.split(',')]
                selected_pdfs = [pdf_mapping[i] for i in selected_indices if i in pdf_mapping]

                # Check for invalid selections
                invalid_selections = set(selected_indices) - set(pdf_mapping.keys())
                if invalid_selections:
                    print(f"⚠️  Warning: Invalid selections ignored: {invalid_selections}")

            except (ValueError, KeyError):
                print("❌ Invalid selection format")
                return

        if not selected_pdfs:
            print("❌ No valid PDFs selected")
            return

        # Process selected PDFs
        print(f"\n🔄 Processing {len(selected_pdfs)} PDF(s)...")

        successful_conversions = 0

        for pdf_path in selected_pdfs:
            print(f"\n📖 Parsing: {pdf_path.name}")

            # Parse exercises
            exercises = self.parse_pdf_exercises(pdf_path)

            if not exercises:
                print(f"❌ No exercises found in {pdf_path.name}")
                continue

            print(f"✅ Found {len(exercises)} exercises")

            # Generate notebook filename
            notebook_name = pdf_path.stem + '.ipynb'
            output_path = self.notebook_targets[doc_type] / notebook_name

            # Check if notebook already exists
            if output_path.exists():
                overwrite = input(f"⚠️  {notebook_name} already exists. Overwrite? (y/n): ").strip().lower()
                if overwrite != 'y':
                    print(f"⏭️  Skipping {pdf_path.name}")
                    continue

            # Generate clean notebook
            self.generate_clean_notebook(exercises, output_path, pdf_path.name)
            successful_conversions += 1

        # Summary
        print(f"\n🎉 Summary:")
        print(f"   Successfully converted: {successful_conversions}/{len(selected_pdfs)} PDFs")
        print(f"   Location: {self.notebook_targets[doc_type]}")

        if successful_conversions > 0:
            print(f"\n📚 You can now open the notebooks with:")
            print(f"   jupyter notebook {self.notebook_targets[doc_type]}")


def main():
    generator = CleanNotebookGenerator()
    generator.run_interactive()


if __name__ == "__main__":
    main()