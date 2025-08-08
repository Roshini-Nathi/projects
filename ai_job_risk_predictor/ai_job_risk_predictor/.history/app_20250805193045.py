import streamlit as st
from utils.resume_parser import extract_text, extract_details
from utils.automation_score import get_automation_score
from utils.predictor import predict_risk
from utils.db import log_prediction
from utils.pdf_report import create_pdf_report
from openai import OpenAI
import os
from dotenv import load_dotenv

from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / '.env'
load_dotenv(dotenv_path=env_path)

print("🔑 OpenAI Key:", os.getenv("OPENAI_API_KEY"))
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="AI vs Job Risk Predictor", layout="centered")
st.title("💼 AI vs Job Risk Predictor")

uploaded_file = st.file_uploader("Upload your resume (PDF/DOCX)", type=["pdf", "docx"])

if uploaded_file:
    with st.spinner("Parsing resume..."):
        text = extract_text(uploaded_file)
        job_title = extract_details(text)
        st.success(f"Detected Job Title: **{job_title}**")

        experience = st.slider("Years of Experience", 0, 30, 1)
        education_level = st.selectbox("Education Level", [0, 1, 2, 3], format_func=lambda x: ["High School", "Bachelor", "Master", "PhD"][x])
        automation_score = get_automation_score(job_title)

        if st.button("Predict Risk"):
            risk = predict_risk({
                "experience": experience,
                "education_level": education_level,
                "automation_score": automation_score
            })
            st.success(f"🚨 Automation Risk: **{risk}%**")

            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You're a career advisor."},
                    {"role": "user", "content": f"My job is {job_title}. Risk is {risk}%. Suggest 3 skills to reduce my automation risk."}
                    ]
                )
            ai_skills = response.choices[0].message.content

            st.info(f"💡 AI Suggestion:\n{ai_skills}")

            # Generate and download report
            report_file = create_pdf_report("User", job_title, risk, ai_skills)
            with open(report_file, "rb") as file:
                st.download_button("📄 Download Risk Report", data=file, file_name=report_file, mime="application/pdf")

            log_prediction({
                "job_title": job_title,
                "experience": experience,
                "education": education_level,
                "automation_score": automation_score,
                "risk": risk
            })
