from flask import Flask, jsonify
from flask_cors import CORS


app = Flask(__name__)
CORS(app)

rounds = [
    {
        "round": "HR",
        "question": "Tell me about yourself.",
        "score": 7,
        "feedback": "Good confidence. Improve clarity."
    },
    {
        "round": "Technical",
        "question": "Explain OOPS concepts.",
        "score": 6,
        "feedback": "Good basics. Revise examples."
    },
    {
        "round": "Managerial",
        "question": "How do you handle pressure?",
        "score": 8,
        "feedback": "Strong mindset and communication."
    }
]
current_round = 0

@app.route("/")
def home():
    return "MockMate backend is running!"

@app.route("/health")
def health():
    return "OK"

@app.route("/interview/start")
def start_interview():
    global current_round
    current_round = 0
    return jsonify(rounds[current_round])

@app.route("/interview/next")
def next_round():
    global current_round
    current_round += 1

    if current_round < len(rounds):
        return jsonify(rounds[current_round])
    else:
        return jsonify({
            "round": "Completed",
            "question": "Interview completed successfully.",
            "score": "",
            "feedback": "Great job! Check your final report."
        })


@app.route("/interview/next")
def next_question():
    return {
        "question": "Tell me about yourself",
        "round": 1
    }

if __name__ == "__main__":
    app.run(debug=False)
