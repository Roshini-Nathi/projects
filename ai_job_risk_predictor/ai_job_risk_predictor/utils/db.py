import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
if not MONGO_URI:
    raise Exception("❌ MONGO_URI is not set in .env")

client = MongoClient(MONGO_URI)
db = client["jobRiskDB"]
logs = db["predictions"]

def log_prediction(data):
    logs.insert_one(data)
