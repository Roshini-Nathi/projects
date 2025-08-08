# utils/resume_parser.py

import pdfplumber
import docx
import re

def extract_text(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(uploaded_file)
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        return extract_text_from_docx(uploaded_file)
    else:
        return ""

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text

def extract_details(text):
    # Simple regex-based job title extraction (customize more if needed)
    possible_titles = [
        r"(software engineer)", r"(data scientist)", r"(web developer)",
        r"(ai engineer)", r"(machine learning engineer)", r"(project manager)",
        r"(marketing manager)", r"(graphic designer)", r"(business analyst)",
        r"(data analyst)", r"(product manager)", r"(cloud engineer)",
        r"(hr manager)", r"(accountant)", r"(devops engineer)", r"(backend developer)"
    ]
    
    text_lower = text.lower()
    for title in possible_titles:
        match = re.search(title, text_lower)
        if match:
            return match.group().title()  # Capitalize the matched job title
    return "Unknown"
