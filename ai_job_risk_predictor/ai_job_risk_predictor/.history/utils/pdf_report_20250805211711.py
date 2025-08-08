from fpdf import FPDF
import os
import unicodedata
import textwrap

class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 16)
        self.cell(0, 10, "AI vs Job Risk Report", ln=True, align="C")

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

def clean_text(text, width=90):
    if not text:
        return "N/A"
    text = text.replace("—", "-").replace("–", "-").replace("’", "'")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("utf-8")
    # Wrap at 90 characters max per line
    return "\n".join(textwrap.wrap(text, width=width, break_long_words=True))

def create_pdf_report(name, job_title, risk, skills):
    pdf = PDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", "", 12)

    job_title = clean_text(job_title)
    skills = clean_text(skills)

    try:
        pdf.multi_cell(0, 10, clean_text(f"Candidate Name: {name}"))
        pdf.ln(1)
        pdf.multi_cell(0, 10, clean_text(f"Detected Job Title: {job_title}"))
        pdf.ln(1)
        pdf.multi_cell(0, 10, clean_text(f"Automation Risk: {risk}%"))
        pdf.ln(1)
        pdf.multi_cell(0, 10, "Recommended Skills to Reduce Risk:\n" + skills)
    except Exception as e:
        pdf.multi_cell(0, 10, clean_text("Error rendering report content."))
        pdf.multi_cell(0, 10, clean_text(f"Exception: {str(e)}"))

    if not os.path.exists("reports"):
        os.makedirs("reports")

    file_path = f"reports/{name.replace(' ', '_')}_risk_report.pdf"
    pdf.output(file_path)
    return file_path
