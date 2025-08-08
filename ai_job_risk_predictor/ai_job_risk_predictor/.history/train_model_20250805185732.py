# train_model.py
import joblib
from sklearn.ensemble import RandomForestClassifier
import pandas as pd

data = pd.read_csv("job_data.csv")  # your data with columns: experience, education_level, automation_score, risk

X = data[["experience", "education_level", "automation_score"]]
y = data["risk"]

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, "model/job_risk_model.pkl")
