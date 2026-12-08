from flask import Flask, render_template, request, jsonify
from chatbot import FAQChatbot

app = Flask(__name__)
chatbot = FAQChatbot("faqs.json")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"answer": "Please type a question first."})

    answer = chatbot.get_answer(question)
    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True)
