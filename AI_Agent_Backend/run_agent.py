import asyncio

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from nolan_agent import root_agent

# ==========================
# SESSION SERVICE
# ==========================

session_service = InMemorySessionService()

runner = Runner(
    agent=root_agent,
    app_name="nolan_movie_agent",
    session_service=session_service
)

# ==========================
# MAIN LOOP
# ==========================

async def main():

    session = await session_service.create_session(
        app_name="nolan_movie_agent",
        user_id="local_user"
    )

    print("Nolan Agent Ready")
    print("Type 'exit' to quit\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        message = types.Content(
            role="user",
            parts=[types.Part(text=user_input)]
        )

        print("\nAgent:")

        async for event in runner.run_async(
            user_id="local_user",
            session_id=session.id,
            new_message=message
        ):

            if hasattr(event, "content"):
                print(event.content)

        print()

# ==========================
# START
# ==========================

asyncio.run(main())