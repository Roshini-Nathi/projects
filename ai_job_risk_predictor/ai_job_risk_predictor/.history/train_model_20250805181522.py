import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Dummy training data
data = pd.DataFrame({
    "experience": [1, 5, 10, 15],
    "education_level": [1, 2, 3, 4],
    "automation_score": [0.1, 0.5, 0.8, 0.9],
    "risk": [0, 0, 1, 1]
})

X = data[["experience", "education_level", "automation_score"]]
y = data["risk"]

model = RandomForestClassifier()
model.fit(X, y)

# Save the model in the correct environment
joblib.dump(model, "model/job_risk_model.pkl")

print("✅ Model trained and saved.")
