def rank_recommendations(results, mood_data, preferences):

    ranked = []

    mood = mood_data.get("mood", "")
    intent = mood_data.get("intent", "")

    preferred_genres = preferences.get("genres", [])

    # ==========================
    # LOOP THROUGH ALL SOURCES
    # ==========================

    for source_name, source_results in results.items():

        docs = source_results.get("documents", [[]])[0]
        metas = source_results.get("metadatas", [[]])[0]

        for doc, meta in zip(docs, metas):

            score = 0

            text = doc.lower()

            title = meta.get("title") or meta.get("name")

            rating = float(meta.get("rating", 0))

            # ==========================
            # MOOD MATCH
            # ==========================

            if mood in text:
                score += 30

            if intent in text:
                score += 20

            # ==========================
            # GENRE MATCH
            # ==========================

            for genre in preferred_genres:

                if genre in text:
                    score += 25

            # ==========================
            # RATING BONUS
            # ==========================

            score += rating * 5

            ranked.append({
                "title": title,
                "score": score,
                "source": source_name,
                "metadata": meta
            })

    # ==========================
    # SORT
    # ==========================

    ranked = sorted(
        ranked,
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked[:10]