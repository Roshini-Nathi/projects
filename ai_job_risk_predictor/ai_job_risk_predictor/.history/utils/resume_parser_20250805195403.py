import fitz  # PyMuPDF
from docx import Document
import os

def extract_text(file):
    filename = file.name.lower()

    if filename.endswith(".pdf"):
        return extract_pdf_text(file)
    elif filename.endswith(".docx"):
        return extract_docx_text(file)
    else:
        return "Unsupported file format."

def extract_pdf_text(file):
    temp_path = "temp_resume.pdf"
    with open(temp_path, "wb") as f:
        f.write(file.getvalue())

    text = ""
    with fitz.open(temp_path) as doc:
        for page in doc:
            text += page.get_text()

    os.remove(temp_path)
    return text

def extract_docx_text(file):
    temp_path = "temp_resume.docx"
    with open(temp_path, "wb") as f:
        f.write(file.getvalue())

    doc = Document(temp_path)
    text = "\n".join([para.text for para in doc.paragraphs])

    os.remove(temp_path)
    return text

def extract_details(text):
    # VERY basic placeholder logic to extract a job title
    import re
    lines = text.splitlines()
    keywords = ["developer", "engineer", "analyst", "manager", "designer", "data scientist"]
    for line in lines:
        for word in keywords:
            if word.lower() in line.lower():
                return word.title()
    return "Unknown"
