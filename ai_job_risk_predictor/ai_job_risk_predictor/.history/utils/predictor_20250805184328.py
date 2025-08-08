import joblib
import numpy as np

model = joblib.load("model/job_risk_model.pkl")

def predict_risk(input_data: dict) -> float:
    features = np.array([[input_data["experience"], input_data["education_level"], input_data["automation_score"]]])
    prediction = model.predict_proba(features)[0][1]  # probability of automation risk
    return round(prediction * 100, 2)
