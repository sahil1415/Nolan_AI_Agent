from tools.mood_tool import detect_mood
from tools.preference_tool import extract_preferences
from tools.retriever_tool import retrieve_recommendations
from tools.ranking_tool import rank_recommendations

# ==========================
# MAIN PIPELINE
# ==========================

def generate_recommendations(user_input):

    # ==========================
    # STEP 1 — MOOD DETECTION
    # ==========================

    mood_data = detect_mood(user_input)

    # ==========================
    # STEP 2 — PREFERENCE EXTRACTION
    # ==========================

    preferences = extract_preferences(user_input)

    # ==========================
    # STEP 3 — VECTOR RETRIEVAL
    # ==========================

    retrieval_results = retrieve_recommendations(user_input)

    # ==========================
    # STEP 4 — RANK RESULTS
    # ==========================

    ranked_results = rank_recommendations(
        retrieval_results,
        mood_data,
        preferences
    )

    # ==========================
    # STEP 5 — FINAL RESPONSE
    # ==========================

    response = {
        "query": user_input,
        "mood": mood_data,
        "preferences": preferences,
        "recommendations": ranked_results
    }

    return response