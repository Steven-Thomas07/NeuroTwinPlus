def mindmate_chat(message):
    message = message.lower()
    if "sad" in message or "depress" in message:
        return "I'm here with you. Try breathing slowly and writing your thoughts."
    elif "stress" in message:
        return "Take a 5-minute walk or play calm music."
    elif "sleep" in message:
        return "Keep a consistent bedtime and avoid screens before sleeping."
    else:
        return "You’re doing great! Small steps each day matter."
