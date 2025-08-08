import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()  # ✅ Load from .env

MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    raise Exception("❌ MONGO_URI is not set. Please define it in your .env file.")

client = MongoClient(MONGO_URI)
db = client["jobRiskDB"]
collection = db["predictions"]

def log_prediction(data: dict):
    collection.insert_one(data)
