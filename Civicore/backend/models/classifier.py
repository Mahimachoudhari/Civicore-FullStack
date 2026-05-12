def classify_complaint(text: str):
    text = text.lower()

    if "water" in text:
        return "Water Supply"
    elif "road" in text:
        return "Roads"
    elif "electricity" in text or "light" in text:
        return "Electricity"
    elif "garbage" in text or "waste" in text:
        return "Sanitation"
    else:
        return "Public Services"