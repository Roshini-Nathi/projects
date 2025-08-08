import docx2txt
import fitz  # PyMuPDF



def extract_details(text):
    # Basic example
    for title in ["Data Scientist", "Software Engineer", "Teacher", "Nurse"]:
        if title.lower() in text.lower():
            return title
    return "unknown"

