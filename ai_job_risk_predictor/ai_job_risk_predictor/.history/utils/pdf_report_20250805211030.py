from fpdf import FPDF
import os

class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 16)
        self.cell(0, 10, "AI vs Job Risk Report", ln=True, align="C")

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

def clean_text(text):
    # Replace unsupported characters with hyphen or space
    return text.replace("—", "-").replace("–", "-")

def create_pdf_report(name, job_title, risk, skills):
    pdf = PDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", "", 12)

    skills = clean_text(skills)  # Clean the skills text before adding

    pdf.multi_cell(0, 10, f"Candidate Name: {name}")
    pdf.multi_cell(0, 10, f"Detected Job Title: {job_title}")
    pdf.multi_cell(0, 10, f"Automation Risk: {risk}%")
    pdf.multi_cell(0, 10, f"Recommended Skills: {skills}")

    if not os.path.exists("reports"):
        os.makedirs("reports")

    file_path = f"reports/{name.replace(' ', '_')}_risk_report.pdf"
    pdf.output(file_path)
    return file_path
