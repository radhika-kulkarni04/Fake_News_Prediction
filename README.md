# 🧠 Fake News Detection Web App

A Machine Learning-based web application that detects whether a news article is **Real or Fake** using Natural Language Processing (NLP) techniques.

---

## 🚀 Features

- 🔍 Detects fake vs real news based on content
- 🧹 Text preprocessing using NLP (stemming, stopwords removal)
- 📊 TF-IDF Vectorization for feature extraction
- 🤖 Logistic Regression model for classification
- 🌐 Flask-based web application
- 🎤 Voice input support (Speech-to-Text)
- 🎨 Modern UI with HTML & CSS

---

## 🧠 Tech Stack

- Python
- Pandas, NumPy
- Scikit-learn
- NLTK
- Flask
- HTML, CSS

---

## 📂 Project Structure
Fake_News_Project/
│
├── data/
│ └── fake_news_dataset.csv
│
├── models/
│ ├── fake_news_model.pkl
│ └── tfidf_vectorizer.pkl
│
├── src/
│ ├── app1.py
│ ├── templates/
│ │ └── index.html
│ └── static/
│ └── style.css
│
├── requirements.txt
└── README.md


---

## ⚙️ How It Works

1. News title + content is taken as input
2. Text is cleaned using NLP techniques:
   - Lowercasing
   - Removing special characters
   - Stopword removal
   - Stemming
3. TF-IDF converts text into numerical vectors
4. Logistic Regression model predicts:
   - ✅ Real News
   - ❌ Fake News

---

## ▶️ Run Locally

### 1️⃣ Clone Repository
git clone https://github.com/radhika-kulkarni04/Fake\_News\_Prediction.git

cd Fake_News_Prediction

### 2️⃣ Install Dependencies
pip install -r requirements.txt

### 3️⃣ Run Flask App
cd src
python app1.py

### 4️⃣ Open Browser
http://127.0.0.1:5000/


---

## 📸 Demo
(demo-Fake_news_prediction.png)
---

## 💡 Future Improvements

- Improve model accuracy using advanced models (LSTM / BERT)
- Add news API integration
- Multi-language support
- Deploy on cloud for public access

---

## 👩‍💻 Author

**Radhika Kulkarni**  
GitHub: https://github.com/radhika-kulkarni04

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
