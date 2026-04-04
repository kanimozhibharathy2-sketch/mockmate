from textblob import TextBlob
from speech_engine.accent import detect_clarity

def analyze_emotion(answer):

    if not answer or len(answer.strip()) < 5:
        return "Nervous"

    blob = TextBlob(answer)
    polarity = blob.sentiment.polarity
    word_count = len(answer.split())

    if word_count < 5:
        return "Nervous"

    if polarity > 0.2 and word_count > 15:
        return "Confident"

    if polarity < -0.2:
        return "Nervous"

    return "Neutral"


def generate_feedback(answer):

    word_count = len(answer.split())

    if word_count < 5:
        return "Your answer is too short. Try explaining more clearly."

    if word_count < 15:
        return "Good attempt. Add examples to strengthen your answer."

    return "Well structured answer. Good explanation."


def full_analysis(answer):

    emotion = analyze_emotion(answer)
    feedback = generate_feedback(answer)
    clarity = detect_clarity(answer)

    return {
        "emotion": emotion,
        "clarity": clarity,
        "feedback": feedback
    }