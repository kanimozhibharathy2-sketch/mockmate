def detect_clarity(answer):

    filler_words = ["um", "uh", "like", "you know"]

    answer_lower = answer.lower()

    filler_count = sum(answer_lower.count(word) for word in filler_words)

    if filler_count > 2:
        return "Unclear"

    if len(answer.split()) < 5:
        return "Unclear"

    return "Clear"