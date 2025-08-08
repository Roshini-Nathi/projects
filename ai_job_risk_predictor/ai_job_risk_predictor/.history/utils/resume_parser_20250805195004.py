import docx2txt
import fitz  # PyMuPDF

import re

def extract_details(text):
    job_titles = ["data scientist", "software engineer", "ml engineer", "frontend developer",
                  "backend developer", "project manager", "teacher", "accountant"]

    for title in job_titles:
        if re.search(rf"\b{title}\b", text.lower()):
            return title.title()

    return "unknown"


def extract_details(text):
    # Basic example
    for title in ["Data Scientist", "Software Engineer", "Teacher", "Nurse"]:
        if title.lower() in text.lower():
            return title
    return "unknown"

