
from flask import Flask, request, jsonify, render_template
import joblib
import fitz  # PyMuPDF
import os

app = Flask(__name__)
UPLOAD_FOLDER = '../data/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load model and vectorizer
model = joblib.load('../models/model.pkl')
vectorizer = joblib.load('../models/vectorizer.pkl')

# Resume text extraction from PDF
def extract_text_from_pdf(pdf_path):
    text = ""
    with fitz.open(pdf_path) as doc:
        for page in doc:
            text += page.get_text()
    return text

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_resume():
    if 'resume_file' not in request.files:
        return "No file uploaded", 400

    file = request.files['resume_file']
    if file.filename == '':
        return "Empty filename", 400

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # Extract and predict
    resume_text = extract_text_from_pdf(filepath)
    vec = vectorizer.transform([resume_text])
    prediction = model.predict(vec)[0]

    # Link image (based on predicted role)
    role_image = {
        "Data Scientist": "images/profile_1.jpg",
        "Backend Developer": "images/profile_2.jpg",
        "Frontend Developer": "images/profile_3.jpg",
        "ML Engineer": "images/profile_1.jpg",
        "DevOps Engineer": "images/profile_2.jpg"
    }.get(prediction, "images/profile_3.jpg")

    return render_template('result.html', role=prediction, image=role_image)

if __name__ == '__main__':
    app.run(debug=True)
