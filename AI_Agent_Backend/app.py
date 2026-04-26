from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import asyncio

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from nolan_agent import root_agent

# ==========================
# FASTAPI
# ==========================

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================
# ADK SETUP
# ==========================

session_service = InMemorySessionService()

runner = Runner(
    agent=root_agent,
    app_name="nolan_agent",
    session_service=session_service
)

# ==========================
# REQUEST MODEL
# ==========================

class QueryRequest(BaseModel):
    query: str

# ==========================
# AGENT RESPONSE
# ==========================

async def get_agent_response(query: str):

    session = await session_service.create_session(
        app_name="nolan_agent",
        user_id="frontend_user"
    )

    message = types.Content(
        role="user",
        parts=[types.Part(text=query)]
    )

    final_response = ""

    async for event in runner.run_async(
        user_id="frontend_user",
        session_id=session.id,
        new_message=message
    ):

        if hasattr(event, "content"):

            parts = getattr(event.content, "parts", [])

            for part in parts:

                if hasattr(part, "text") and part.text:

                    final_response += part.text

    return final_response

# ==========================
# ROUTE
# ==========================

@app.post("/recommend")
async def recommend_movies(request: QueryRequest):

    response = await get_agent_response(
        request.query
    )

    return {
        "response": response
    }