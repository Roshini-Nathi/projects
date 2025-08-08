import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib

# Load dataset
df = pd.read_csv('../data/reviews.csv')

# Features and labels
X = df['review']
y = df['label']

# Pipeline: TF-IDF + Logistic Regression
model = Pipeline([
    ('tfidf', TfidfVectorizer(stop_words='english')),
    ('clf', LogisticRegression())
])

# Train the model
model.fit(X, y)

# Save the model
joblib.dump(model, '../backend/model.pkl')
print("✅ Model trained and saved as model.pkl")
