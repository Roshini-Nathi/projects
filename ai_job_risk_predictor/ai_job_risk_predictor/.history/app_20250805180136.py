import streamlit as st
from utils.predictor import predict_risk
from utils.db import log_prediction

st.title("🤖 AI vs Job Risk Predictor")

with st.form("job_form"):
    job_title = st.text_input("Job Title")
    experience = st.slider("Years of Experience", 0, 40, 2)
    education_level = st.selectbox("Education Level", [1, 2, 3, 4])  # 1: HS, 2: UG, 3: PG, 4: PhD
    automation_score = st.slider("Automation Score (0 = Safe, 1 = High Risk)", 0.0, 1.0, 0.5)
    submit = st.form_submit_button("Predict Risk")

if submit:
    input_data = {
        "job_title": job_title,
        "experience": experience,
        "education_level": education_level,
        "automation_score": automation_score
    }
    risk = predict_risk(input_data)
    st.success(f"📊 Predicted Job Risk: {risk}%")

    log_prediction({**input_data, "predicted_risk": risk})
