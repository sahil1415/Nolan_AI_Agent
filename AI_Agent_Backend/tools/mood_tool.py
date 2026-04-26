def detect_mood(user_input):

    text = user_input.lower()

    mood_data = {
        "mood": "neutral",
        "energy": "medium",
        "intent": "general"
    }

    # Sad / Lonely
    if any(word in text for word in [
        "sad",
        "lonely",
        "empty",
        "heartbroken",
        "depressed"
    ]):

        mood_data["mood"] = "sad"
        mood_data["energy"] = "low"
        mood_data["intent"] = "comfort"

    # Stress / Exhaustion
    elif any(word in text for word in [
        "tired",
        "burned out",
        "exhausted",
        "stressed"
    ]):

        mood_data["mood"] = "fatigued"
        mood_data["energy"] = "low"
        mood_data["intent"] = "light"

    # Happy
    elif any(word in text for word in [
        "happy",
        "excited",
        "joyful"
    ]):

        mood_data["mood"] = "happy"
        mood_data["energy"] = "high"
        mood_data["intent"] = "fun"

    # Dark / Psychological
    elif any(word in text for word in [
        "dark",
        "mind bending",
        "psychological"
    ]):

        mood_data["mood"] = "intense"
        mood_data["energy"] = "high"
        mood_data["intent"] = "thriller"

    return mood_data