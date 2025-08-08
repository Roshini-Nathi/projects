import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client["jobRiskDB"]
collection = db["predictions"]

def log_prediction(data):
    collection.insert_one(data)
