from pathlib import Path
import fitz # PyMuPDF
from docx import Document


def extractTextFromPDF(FilePath):
    text = []

    with fitz.open(FilePath) as pdf:
        for pageNumber, page in enumerate(pdf):
            pageText = page.getText()
            text.append(pageText)

    return "\n".join(text)

def extractTextFromDOCX(FilePath):
    document = Document(FilePath)
    text = []
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text.append(paragraph.text)

    for table in document.tables:
        for row in table.rows:
            row_text =[
                cell.text.strip()
                for cell in row.cells
            ]
            text.append(" | ".join(row_text))

    return "\n".join(text)


def ExtractResumeText(filePath):
    path=Path(filePath)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {filePath}")

    extension = path.suffix.lower()

    if extension == ".pdf":
        return extractTextFromPDF(filePath)
    elif extension == ".docx":
        return extractTextFromDOCX(filePath)
    else:
        raise ValueError(f"Only PDF and DOCX files are supported. Unsupported file type: {extension}")

    