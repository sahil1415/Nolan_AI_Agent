def extract_preferences(user_input):

    text = user_input.lower()

    preferences = {
        "genres": [],
        "pace": None,
        "media_type": None
    }

    # Genres
    genres = [
        "thriller",
        "romance",
        "comedy",
        "drama",
        "sci-fi",
        "horror",
        "action",
        "fantasy"
    ]

    for genre in genres:

        if genre in text:
            preferences["genres"].append(genre)

    # Pace
    if "slow" in text:
        preferences["pace"] = "slow"

    elif "fast" in text:
        preferences["pace"] = "fast"

    # Media type
    if "series" in text or "tv show" in text:
        preferences["media_type"] = "tv"

    elif "movie" in text:
        preferences["media_type"] = "movie"

    return preferences