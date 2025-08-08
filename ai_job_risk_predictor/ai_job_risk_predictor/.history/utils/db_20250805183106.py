import os
from pymongo import MongoClient
from pymongo.errors import ConfigurationError
from dotenv import load_dotenv
load_dotenv()


MONGO_URI = os.getenv("MONGO_URI")
if not MONGO_URI:
    raise Exception("❌ MONGO_URI is not set. Please define it in your .env file.")

try:
    client = MongoClient(MONGO_URI)
    db = client["job_risk_db"]
    collection = db["predictions"]
except ConfigurationError as e:
    raise Exception(f"❌ MongoDB connection error: {e}")
