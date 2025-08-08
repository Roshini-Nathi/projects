from fpdf import FPDF
import os

class PDF(FPDF):
    def __init__(self):
        super().__init__()
        self.add_page()
        self.add_font("ArialUnicode", "", "ArialUnicodeMS.ttf", uni=True)
        self.set_font("ArialUnicode", size=12)

def create_pdf_report(name, job_title, risk, skills):
    pdf = PDF()
    pdf.multi_cell(0, 10, txt=f"Hello {name},\n\nJob Title: {job_title}\n\nEstimated Automation Risk: {risk}%\n\nRecommended Skills: {skills}")
    output_path = "report.pdf"
    pdf.output(output_path)
    return output_path
