import pdfplumber
import docx2txt

def extract_text(file):
    if file.name.endswith('.pdf'):
        return extract_text_from_pdf(file)
    elif file.name.endswith('.docx'):
        return extract_text_from_docx(file)
    else:
        return ""

def extract_text_from_pdf(file):
    try:
        with pdfplumber.open(file) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""
            return text.strip()
    except Exception as e:
        return ""

def extract_text_from_docx(file):
    try:
        return docx2txt.process(file).strip()
    except Exception:
        return ""

def extract_details(text):
    if not text:
        return "Unknown"

    lower_text = text.lower()

    # Very simple keyword-based detection
    job_keywords = [
        "software engineer", "data analyst", "data scientist", "web developer",
        "full stack developer", "ai engineer", "machine learning engineer",
        "project manager", "business analyst", "network engineer", "frontend developer"
    ]

    for keyword in job_keywords:
        if keyword in lower_text:
            return keyword.title()

    return "Unknown"
