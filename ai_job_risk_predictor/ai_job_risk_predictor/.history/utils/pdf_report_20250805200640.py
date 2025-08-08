from fpdf import FPDF
import os
import re

def remove_unicode_chars(text):
    # Keep only ASCII characters (basic English)
    return re.sub(r'[^\x00-\x7F]+', '', text)

def create_pdf_report(name, job_title, risk, skills):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)

    clean_skills = remove_unicode_chars(skills)

    pdf.cell(200, 10, txt="AI Job Risk Assessment Report", ln=True, align='C')
    pdf.ln(10)
    pdf.cell(0, 10, txt=f"Name: {name}", ln=True)
    pdf.cell(0, 10, txt=f"Detected Job Title: {job_title}", ln=True)
    pdf.cell(0, 10, txt=f"Predicted Automation Risk: {risk:.1f}%", ln=True)
    pdf.multi_cell(0, 10, txt=f"Recommended Skills: {clean_skills}")

    output_path = os.path.join("reports", f"{name}_report.pdf")
    os.makedirs("reports", exist_ok=True)
    pdf.output(output_path)
    return output_path
