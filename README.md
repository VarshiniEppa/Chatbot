# Chatbot

An NLP-based FAQ chatbot built with Python, NLTK, Scikit-learn, and Flask. It answers questions about Python programming by finding the closest matching FAQ using TF-IDF and cosine similarity.

## Features

- Simple web-based chat interface
- FAQ dataset stored in JSON
- Text preprocessing using NLTK's Porter Stemmer
- TF-IDF vectorization
- Cosine similarity to find the closest FAQ
- Fallback response when no close FAQ is found

## Technologies Used

- Python
- Flask
- NLTK
- Scikit-learn
- HTML
- CSS
- JavaScript

## Project Structure

```text
Chatbot/
├── app.py
├── chatbot.py
├── faqs.json
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Run Locally

1. Clone this repository:

   ```bash
   git clone https://github.com/VarshiniEppa/Chatbot.git
   cd Chatbot
   ```

2. Create and activate a virtual environment (Windows PowerShell):

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the Flask application:

   ```bash
   python app.py
   ```

5. Open the local address shown in the terminal (usually http://127.0.0.1:5000).

## How It Works

1. The chatbot loads FAQ questions and answers from `faqs.json`.
2. NLTK tokenizes and stems words during text preprocessing.
3. Scikit-learn converts FAQ questions into TF-IDF vectors.
4. When a user submits a question, the chatbot converts it into a vector.
5. Cosine similarity compares it with the stored FAQ questions.
6. The answer belonging to the closest match is returned if it passes the similarity threshold.

## Customizing FAQs

Edit `faqs.json` to add more questions and answers. Keep the same JSON structure:

```json
{
  "question": "Your question here?",
  "answer": "Your answer here."
}
```

Restart the application after changing the FAQ data.

## Internship Task

This project is created for CodeAlpha Artificial Intelligence Internship - Task 2: Chatbot for FAQs.
