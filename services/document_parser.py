
from pathlib import Path
import pymupdf
from docx import Document


def extractTextFromPDF(filePath):
    text = []

    with pymupdf.open(filePath) as pdf:
        for pageNumber, page in enumerate(pdf):
            pageText = page.get_text()
            text.append(pageText)

    return "\n".join(text)


def extractTextFromDOCX(filePath):
    document = Document(filePath)

    text = []

    # Extract paragraphs
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text.append(paragraph.text)

    # Extract tables
    for table in document.tables:
        for row in table.rows:
            rowText = [
                cell.text.strip()
                for cell in row.cells
            ]
            text.append(" | ".join(rowText))

    return "\n".join(text)


def ExtractResumeText(filePath):
    path = Path(filePath)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {filePath}")

    extension = path.suffix.lower()

    if extension == ".pdf":
        return extractTextFromPDF(path)

    elif extension == ".docx":
        return extractTextFromDOCX(path)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")
