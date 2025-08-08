import fitz  # PyMuPDF
from docx import Document

def extract_text_from_pdf(path):
    doc = fitz.open(path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def extract_text_from_docx(path):
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs])

def extract_resume_data(path):
    text = extract_text_from_pdf(path) if path.endswith(".pdf") else extract_text_from_docx(path)

    # Very basic parsing logic (can improve)
    job_title = "Software Developer" if "developer" in text.lower() else "Data Entry"
    experience = 2 if "experience" in text.lower() else 0
    education_level = 1 if "bachelor" in text.lower() else 0

    return {
        "job_title": job_title,
        "experience": experience,
        "education_level": education_level,
        "automation_score": 85  # Will be looked up later
    }
