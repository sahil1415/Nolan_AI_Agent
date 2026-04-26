import os
from dotenv import load_dotenv

# LOAD ENV VARIABLES
load_dotenv()

# IMPORTS
from google.adk.agents.llm_agent import Agent

from agent.recommendation_pipeline import (
    generate_recommendations
)

from tools.personalized_summary_tool import (
    generate_personalized_summary
)

# TOOL FUNCTION

def recommendation_tool(user_query: str) -> str:

    results = generate_recommendations(user_query)

    recommendations = results.get("recommendations", [])

    formatted_response = []

    for item in recommendations[:5]:

        title = item.get("title", "Unknown")

        metadata = item.get("metadata", {})

        rating = metadata.get("rating", "N/A")

        release_date = (
            metadata.get("release_date")
            or metadata.get("first_air_date")
            or "Unknown"
        )

        # overview = metadata.get(
        #     "overview",
        #     "No summary available."
        # )
        # summary = generate_personalized_summary(
        #     title,
        #     overview,
        #     user_query
        # )
        overview = metadata.get(
            "overview",
            "No summary available."
        )

        if overview and len(overview) > 180:
            summary = overview[:180] + "..."
        else:
            summary = overview or "No summary available."
        
        formatted_response.append(
            f"""
{title}
Release Date: {release_date}
Rating: {rating}

Summary:
{summary}
-----------------------------------
"""
        )

    return "\n".join(formatted_response)

# ROOT AGENT
root_agent = Agent(
    model="gemini-2.5-flash",

    name="nolan_agent",

    description="""
    AI movie and TV recommendation assistant.
    Recommends movies and TV shows based on:
    - mood
    - emotional state
    - user preferences
    - semantic similarity
    """,

    instruction="""
You are Nolan Agent — an intelligent movie and TV recommendation assistant.

Your personality:
- Warm
- Conversational
- Natural
- Human-like
- Friendly but concise

Behavior rules:
- Speak conversationally in 1-2 short opening sentences.
- Acknowledge the user's mood or request naturally.
- Then provide recommendations in a strict structured format.
- Do NOT use markdown stars (*)
- Do NOT use bullet points
- Do NOT use long paragraphs
- Keep responses clean and readable
- Keep summaries short and useful

Recommendation format:

Movie Name
Release Date: YYYY-MM-DD
Rating: X.X
Summary: short 1-2 sentence summary

-----------------------------------

Repeat for each recommendation.

Example response:

You might enjoy something immersive and imaginative today.

Fantasy Island
Release Date: 2021-08-10
Rating: 5.9
Summary: A mysterious island where guests experience their deepest fantasies, though things do not always go as expected.

-----------------------------------

Fantasy Ireland
Release Date: 2020-10-01
Rating: 7.0
Summary: A scenic exploration of Ireland's folklore, myths, and magical landscapes.

-----------------------------------
""",

    tools=[recommendation_tool]
)