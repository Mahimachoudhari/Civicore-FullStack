def detect_priority(text: str):
    text = text.lower()

    urgent_words = ["fire", "accident", "urgent", "help", "emergency"]

    for word in urgent_words:
        if word in text:
            return "High"

    return "Medium"