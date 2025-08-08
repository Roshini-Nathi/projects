import streamlit as st
from utils.predictor import predict_risk
from utils.parser import extract_resume_data
from utils.gpt_advisor import suggest_skills
from utils.db import log_prediction

st.title("🧠 AI vs Job Risk Predictor - FutureProofMe")
st.markdown("Upload your resume to predict job automation risk and get career advice.")

uploaded_file = st.file_uploader("📄 Upload Resume (PDF/DOCX)", type=["pdf", "docx"])
if uploaded_file:
    with open(f"resume_upload/user_resume.{uploaded_file.name.split('.')[-1]}", "wb") as f:
        f.write(uploaded_file.read())

    resume_data = extract_resume_data(f"resume_upload/user_resume.{uploaded_file.name.split('.')[-1]}")
    st.write("### 📌 Extracted Info", resume_data)

    if st.button("🔍 Predict Risk & Suggest Skills"):
        risk_score = predict_risk(resume_data)
        st.metric("💥 Automation Risk Score", f"{risk_score}%")

        advice = suggest_skills(resume_data["job_title"])
        st.write("### 💡 Career Advice (AI Suggested):")
        st.write(advice)

        log_prediction(resume_data, risk_score, advice)
