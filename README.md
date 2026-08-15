AI Helpdesk Chatbot

An AI-powered College Helpdesk chatbot built using Natural Language Processing (NLP) and Machine Learning to understand student queries and provide relevant automated responses.

About the Project

The AI Helpdesk is designed as a virtual assistant for college students. It can identify the intent behind a student's question and return an appropriate response.

The project focuses on building a practical NLP-based system that can handle common college-related queries such as academics, attendance, examinations, departments, facilities, and general student support.

Features

- Intent-based query classification
- NLP-based text processing
- Automated responses
- 20 different intents
- Custom training dataset with 124 examples
- Confidence-based prediction
- Simple chatbot interface
- Flask-based backend

Technologies Used

- Python
- Natural Language Processing
- Scikit-learn
- Pandas
- NumPy
- Flask
- HTML
- CSS
- JavaScript

Project Structure

AI-Helpdesk/
│
├── app.py
├── train.py
├── intents.json
├── model.pkl
├── vectorizer.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── README.md

How It Works

User Query
    ↓
Text Preprocessing
    ↓
TF-IDF / Feature Extraction
    ↓
Intent Classification
    ↓
Predicted Intent
    ↓
Relevant Response

Installation

Clone the repository:

git clone <your-repository-link>
cd AI-Helpdesk

Install the required dependencies:

pip install -r requirements.txt

Run the application:

python app.py

Then open the local Flask URL shown in the terminal.

Example Queries

What is the attendance requirement?
When are the exams?
How can I contact my department?
Where is the college office?

The chatbot processes the query, predicts the most relevant intent, and generates the corresponding response.

Dataset

The chatbot was trained using a custom dataset containing:

- 20 intents
- 124 training examples
- College-related student queries

Future Improvements

- Expand the training dataset
- Add multilingual support
- Improve intent classification
- Add voice-based interaction
- Integrate an LLM for more natural responses
- Deploy the chatbot as a web service
- Connect it with real-time college information

Goal

The main goal of this project is to explore how NLP and Machine Learning can be used to build useful AI systems for real-world educational environments.

---

Built as a practical AI/NLP project for learning, experimentation, and real-world application.# -AI-Helpdesk
AI-powered College Helpdesk chatbot using NLP and machine learning to classify student queries and provide automated responses.
