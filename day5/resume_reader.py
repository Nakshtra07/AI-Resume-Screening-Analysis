from pathlib import Path
from pypdf import PdfReader
from docx import Document

def read_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def read_docx(file_path):
    doc = Document(file_path)
    text = "\n".join([para.text for para in doc.paragraphs])
    
    for table in doc.tables:
        for row in table.rows:
            cells = [cell.text for cell in row.cells]
            text += "\n" + " ".join(cells)
            
    return text

def read_resume(file_path):
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return read_pdf(file_path)

    elif extension == ".docx":
        return read_docx(file_path)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")