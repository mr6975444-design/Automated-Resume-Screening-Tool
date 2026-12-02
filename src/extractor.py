
from pathlib import Path

import pdfplumber
from docx import Document


def extract_text(file_path):
    """
    Extract text from TXT, PDF, or DOCX resume files.
    """

    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if extension == ".txt":
        return file_path.read_text(encoding="utf-8")

    elif extension == ".pdf":
        text = []

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text.append(page_text)

        return "\n".join(text)

    elif extension == ".docx":
        document = Document(file_path)

        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )
