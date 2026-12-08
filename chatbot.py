import json
import re
from pathlib import Path

from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity


class FAQChatbot:
    """Finds the closest FAQ question using TF-IDF and cosine similarity."""

    def __init__(self, faq_file, threshold=0.20):
        self.faq_file = Path(faq_file)
        self.threshold = threshold
        self.stemmer = PorterStemmer()
        self.stop_words = set(ENGLISH_STOP_WORDS)
        self.faqs = self._load_faqs()

        self.questions = [item["question"] for item in self.faqs]
        self.vectorizer = TfidfVectorizer(
            tokenizer=self._preprocess,
            token_pattern=None,
            lowercase=False
        )
        self.question_vectors = self.vectorizer.fit_transform(self.questions)

    def _load_faqs(self):
        with self.faq_file.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list) or not data:
            raise ValueError("faqs.json must contain a non-empty list of FAQs.")
        return data

    def _preprocess(self, text):
        words = re.findall(r"[a-zA-Z]+", text.lower())
        return [
            self.stemmer.stem(word)
            for word in words
            if word not in self.stop_words
        ]

    def get_answer(self, question):
        question_vector = self.vectorizer.transform([question])
        scores = cosine_similarity(question_vector, self.question_vectors)[0]
        best_index = scores.argmax()
        best_score = scores[best_index]

        if best_score < self.threshold:
            return (
                "Sorry, I couldn't find a close match. "
                "Please try asking in a different way."
            )

        return self.faqs[best_index]["answer"]
