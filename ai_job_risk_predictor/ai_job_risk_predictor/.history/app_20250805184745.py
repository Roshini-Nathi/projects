import streamlit as st
from utils.predictor import predict_risk
from utils.db import log_prediction

st.title("💼 AI vs Job Risk Predictor")

st.markdown("Upload your resume or fill details to know your job automation risk.")

experience = st.number_input("Years of Experience", min_value=0, max_value=50)
education = st.selectbox("Education Level", ["High School", "Bachelor", "Master", "PhD"])
automation_score = st.slider("Automation Score (%)", min_value=0, max_value=100)

# Optional: Map education to numeric
education_map = {"High School": 1, "Bachelor": 2, "Master": 3, "PhD": 4}

if st.button("Predict Risk"):
    input_data = {
        "experience": experience,
        "education_level": education_map[education],
        "automation_score": automation_score
    }

    risk_percent = predict_risk(input_data)

    st.success(f"🧠 Your job risk due to automation is estimated at **{risk_percent}%**")

    # Log result
    log_prediction({
        "experience": experience,
        "education": education,
        "automation_score": automation_score,
        "predicted_risk": risk_percent
    })
