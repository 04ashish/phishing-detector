# 🛡️ AI-Driven Phishing Email Detection using NLP

An AI-powered web application that detects phishing emails using **Natural Language Processing (NLP)** and **Machine Learning**. The system analyzes email content, extracts meaningful features, and classifies emails as **Phishing** or **Legitimate** with high accuracy.

> 🎓 Developed as a Summer Internship Project.

---

## 🌐 Live Demo

🔗 **Application:** https://divishaiphisingmail.streamlit.app

---

## 📂 GitHub Repository

Replace with your repository link:

https://github.com/04ashish/phishing-detector

---

# 📖 Overview

Phishing emails are one of the most common cyber threats used to steal sensitive information such as passwords, banking credentials, and personal data.

This project leverages **Machine Learning** and **Natural Language Processing (NLP)** to automatically identify phishing emails by analyzing textual content and linguistic patterns.

The application provides a simple and intuitive web interface where users can paste email text and instantly receive a prediction.

---

# ✨ Features

- 🔍 Real-time phishing email detection
- 🤖 Machine Learning based classification
- 📝 Natural Language Processing (NLP)
- 📊 Prediction confidence score
- ⚡ Fast and lightweight Streamlit interface
- 🎯 Easy-to-use user interface
- 📈 High accuracy text classification
- 🌐 Deployable on Streamlit Community Cloud
- 📱 Responsive design

---

# 🧠 Machine Learning Workflow

```
Email Text
      │
      ▼
Data Cleaning
      │
      ▼
Text Preprocessing
      │
      ▼
TF-IDF Vectorization
      │
      ▼
Machine Learning Model
      │
      ▼
Prediction
      │
      ▼
Phishing / Legitimate
```

---

# 🛠️ Technologies Used

## Programming Language

- Python 3

## Machine Learning

- Scikit-learn
- Logistic Regression
- Naive Bayes
- Random Forest

## NLP

- NLTK
- TF-IDF Vectorizer

## Data Processing

- Pandas
- NumPy

## Visualization

- Matplotlib
- Seaborn

## Web Framework

- Streamlit

## Model Serialization

- Joblib

---

# 📁 Project Structure

```
phishing-detector/

│── app.py
│── requirements.txt
│── preprocessing.py
│── features.py
│── phishing_model.joblib
│── vectorizer.joblib
│── README.md
│
├── assets/
├── data/
├── models/
└── screenshots/
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/04ashish/phishing-detector.git

cd phishing-detector
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

---

# 📊 Model Pipeline

- Data Collection
- Data Cleaning
- Text Preprocessing
- Tokenization
- Stopword Removal
- Lemmatization
- TF-IDF Feature Extraction
- Model Training
- Prediction
- Evaluation

---

# 📈 Evaluation Metrics

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

---

# 📸 Screenshots

Add screenshots of:

- Home Page
- Email Input Screen
- Prediction Result
- Confidence Score
- Dashboard

Example:

```
screenshots/

home.png
prediction.png
dashboard.png
```

---

# 🚀 Deployment

The application is deployed on **Streamlit Community Cloud**.

### Live URL

https://divishaiphisingmail.streamlit.app

---

# 🎯 Future Improvements

- Deep Learning (LSTM/BERT)
- URL analysis
- Attachment scanning
- Email header analysis
- Explainable AI (XAI)
- API integration
- User authentication
- Batch email detection
- Browser extension
- Email client integration

---

# 👨‍💻 Author

**Ashish Tiwari**

B.Tech Computer Science & Engineering

GitHub: https://github.com/04ashish

LinkedIn: https://linkedin.com/in/ashish-tiwari-2646a32a6

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to your branch
5. Create a Pull Request

---

# 📜 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates further improvements.

---

## 🙏 Acknowledgements

- Streamlit
- Scikit-learn
- NLTK
- Pandas
- NumPy
- Open Source Community

---

## 📬 Contact

For any questions, suggestions, or collaboration opportunities:

📧 Email: **ashishtiwarics27@gmail.com**

💼 LinkedIn: **www.linkedin.com/in/ashish-tiwari-dev**

🐙 GitHub: **https://github.com/04ashish**
