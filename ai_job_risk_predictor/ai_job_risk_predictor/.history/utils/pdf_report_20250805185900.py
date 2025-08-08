from fpdf import FPDF

def create_pdf_report(name, title, risk, skills):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Job Risk Report", ln=True, align="C")
    pdf.ln(10)
    pdf.cell(200, 10, txt=f"Name: {name}", ln=True)
    pdf.cell(200, 10, txt=f"Job Title: {title}", ln=True)
    pdf.cell(200, 10, txt=f"Risk Score: {risk}%", ln=True)
    pdf.multi_cell(0, 10, txt=f"Recommended Skills: {skills}")
    
    filename = f"{name}_job_risk_report.pdf"
    pdf.output(filename)
    return filename
