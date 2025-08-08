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

def clean_text(text):
    # Normalize and remove problematic unicode characters
    text = text.replace("—", "-").replace("–", "-").replace("’", "'")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("utf-8")
    
    # Break up very long strings without spaces (e.g., > 50 chars)
    def break_long_words(t, maxlen=50):
        return ' '.join(textwrap.wrap(t, width=maxlen, break_long_words=True))
    
    return break_long_words(text)

def create_pdf_report(name, job_title, risk, skills):
    pdf = PDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", "", 12)

    # Clean text
    job_title = clean_text(job_title)
    skills = clean_text(skills)

    try:
        pdf.multi_cell(0, 10, f"Candidate Name: {name}")
        pdf.multi_cell(0, 10, f"Detected Job Title: {job_title}")
        pdf.multi_cell(0, 10, f"Automation Risk: {risk}%")
        pdf.multi_cell(0, 10, f"Recommended Skills:\n{skills}")
    except Exception as e:
        pdf.multi_cell(0, 10, "⚠️ Error rendering text in report.")
        pdf.multi_cell(0, 10, f"Error: {str(e)}")

    if not os.path.exists("reports"):
        os.makedirs("reports")

    file_path = f"reports/{name.replace(' ', '_')}_risk_report.pdf"
    pdf.output(file_path)
    return file_path
