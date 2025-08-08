from fastapi import FastAPI
from pydantic import BaseModel
import joblib

# Load model
model = joblib.load("model.pkl")

app = FastAPI()

class ReviewRequest(BaseModel):
    review: str

@app.post("/predict")
def predict_review(data: ReviewRequest):
    prediction = model.predict([data.review])[0]
    label = "Fake" if prediction == 1 else "Genuine"
    return {"prediction": label}
