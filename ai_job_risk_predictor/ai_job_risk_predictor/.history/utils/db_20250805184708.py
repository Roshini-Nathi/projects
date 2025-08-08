import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Load .env file
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
if not MONGO_URI:
    raise Exception("❌ MONGO_URI is not set. Please define it in your .env file.")

try:
    client = MongoClient(MONGO_URI)
    db = client["jobRiskDB"]
    collection = db["predictions"]
except Exception as e:
    raise Exception(f"❌ MongoDB connection error: {e}")

def log_prediction(data: dict):
    collection.insert_one(data)
