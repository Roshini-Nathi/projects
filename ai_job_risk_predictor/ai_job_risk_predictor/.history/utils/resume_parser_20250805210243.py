import pdfplumber
import docx2txt
from io import BytesIO

def extract_text(uploaded_file):
    if uploaded_file.name.endswith(".pdf"):
        try:
            return extract_text_from_pdf(uploaded_file)
        except Exception as e:
            print(f"[ERROR] PDF parsing failed: {e}")
            return " "
    elif uploaded_file.name.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)
    else:
        return "Unsupported file format"

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(BytesIO(file.read())) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def extract_text_from_docx(file):
    return docx2txt.process(BytesIO(file.read()))

def extract_details(text):
    import re
    job_titles = ["Software Engineer", "Data Scientist", "Project Manager", "Business Analyst",
                  "AI Engineer", "ML Engineer", "Web Developer", "Graphic Designer"]
    for title in job_titles:
        if re.search(rf"\b{title}\b", text, re.IGNORECASE):
            return title
    return "Unknown"
