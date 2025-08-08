import docx2txt
import fitz  # PyMuPDF

def extract_text(file):
    text = ""
    if file.name.endswith(".pdf"):
        doc = fitz.open(stream=file.read(), filetype="pdf")
        for page in doc:
            text += page.get_text()
    elif file.name.endswith(".docx"):
        text = docx2txt.process(file)
    return text

def extract_details(text):
    # Basic example
    for title in ["Data Scientist", "Software Engineer", "Teacher", "Nurse"]:
        if title.lower() in text.lower():
            return title
    return "unknown"

