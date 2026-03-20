from flask import Flask, render_template, request
import joblib
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download('stopwords')

app = Flask(__name__)

# Load model
model = joblib.load("../models/fake_news_model.pkl")
tfidf = joblib.load("../models/tfidf_vectorizer.pkl")

ps = PorterStemmer()
stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = text.lower()
    text = re.sub('[^a-zA-Z]', ' ', text)
    words = text.split()
    words = [ps.stem(word) for word in words if word not in stop_words]
    return " ".join(words)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    title = request.form['title']
    text = request.form['text']

    content = title + " " + text
    cleaned = clean_text(content)
    vector = tfidf.transform([cleaned])
    result = model.predict(vector)[0]

    if result == 1:
        prediction = "Real News ✅"
    else:
        prediction = "Fake News ❌"

    return render_template('index.html', prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)