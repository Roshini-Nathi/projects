import streamlit as st
import requests

st.set_page_config(page_title="Fake Product Review Detector")

st.title("🕵️‍♂️ Fake Product Review Detector")

review = st.text_area("Enter a product review:")

if st.button("Check Review"):
    if review.strip():
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json={"review": review}
        )
        result = response.json()
        st.success(f"🧠 Prediction: **{result['prediction']}**")
    else:
        st.warning("Please enter a review before submitting.")
