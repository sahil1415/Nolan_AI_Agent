import os
from dotenv import load_dotenv
# ==========================
# CONFIG
# ==========================

load_dotenv()
print(os.getenv("TMDB_BEARER_TOKEN"))