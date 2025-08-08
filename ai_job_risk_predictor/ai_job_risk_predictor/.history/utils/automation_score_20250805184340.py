import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("OPENAI_API_KEY"))

model = genai.GenerativeModel("gemini-pro")

def suggest_skills(job_title):
    prompt = f"My job title is {job_title}. What skills can I learn to reduce automation risk?"
    response = model.generate_content(prompt)
    return response.text
