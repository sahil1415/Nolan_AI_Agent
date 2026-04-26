import os
from dotenv import load_dotenv
from google import genai

# ==========================
# LOAD ENV VARIABLES
# ==========================

load_dotenv()

# ==========================
# GEMINI CLIENT
# ==========================

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# ==========================
# PERSONALIZED SUMMARY
# ==========================

def generate_personalized_summary(
    title,
    overview,
    user_query
):

    prompt = f"""
User request:
{user_query}

Movie Title:
{title}

Movie Overview:
{overview}

Rewrite this overview into a short personalized summary.

Rules:
- 1 to 2 sentences only
- conversational tone
- mention why this fits the user's mood
- keep concise
- avoid spoilers
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text.strip()