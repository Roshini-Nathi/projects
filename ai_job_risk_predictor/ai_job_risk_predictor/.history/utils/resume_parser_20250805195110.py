# utils/resume_parser.py

import textract
import os

def extract_text(file):
    # Save uploaded file temporarily
    temp_path = "temp_resume"
    os.makedirs(temp_path, exist_ok=True)

    file_path = os.path.join(temp_path, file.name)
    with open(file_path, "wb") as f:
        f.write(file.getvalue())

    # Extract text using textract
    text = textract.process(file_path).decode("utf-8")

    os.remove(file_path)
    return text


def extract_details(text):
    import re

    job_titles = [
        "data scientist", "software engineer", "teacher", "ml engineer",
        "web developer", "frontend developer", "backend developer", "project manager"
    ]

    for title in job_titles:
        if re.search(rf"\b{title}\b", text.lower()):
            return title.title()

    return "unknown"
