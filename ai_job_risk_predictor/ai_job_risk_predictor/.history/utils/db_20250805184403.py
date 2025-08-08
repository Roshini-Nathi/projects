import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
mongo_uri = os.getenv("MONGO_URI")
if not mongo_uri:
    raise Exception("❌ MONGO_URI is not set. Please define it in your .env file.")

try:
    client = MongoClient(mongo_uri)
    db = client["jobRiskDB"]
    logs = db["predictions"]
except Exception as e:
    raise Exception(f"❌ MongoDB connection error: {e}")

def log_prediction(data, risk_score, advice):
    logs.insert_one({
        **data,
        "risk_score": risk_score,
        "advice": advice
    })
