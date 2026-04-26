import requests
import pandas as pd
import json
import os
import time
from datetime import datetime
from dotenv import load_dotenv
# ==========================
# CONFIG
# ==========================

load_dotenv()

BASE_URL = "https://api.themoviedb.org/3/discover/movie"

HEADERS = {
    "accept": "application/json",
    "Authorization": f"Bearer {os.getenv('TMDB_BEARER_TOKEN')}"
}

# ==========================
# CREATE FOLDERS
# ==========================

os.makedirs("AI_Agent_Backend/data/movie/raw_data", exist_ok=True)
os.makedirs("AI_Agent_Backend/data/movie/clean_data", exist_ok=True)
os.makedirs("AI_Agent_Backend/data/movie/metadata", exist_ok=True)

CSV_PATH = "AI_Agent_Backend/data/movie/clean_data/movies.csv"
SYNC_FILE = "AI_Agent_Backend/data/movie/metadata/last_sync.json"

# ==========================
# LOAD LAST SYNC
# ==========================

if os.path.exists(SYNC_FILE):

    with open(SYNC_FILE, "r") as f:
        sync_data = json.load(f)

    last_sync = sync_data.get("last_sync")

    print(f"Incremental Sync From: {last_sync}")

else:

    # First run → fetch full history
    last_sync = "1900-01-01"

    print("No previous sync found")
    print("Running FULL MOVIE LOAD")

# ==========================
# TODAY DATE
# ==========================

today_date = datetime.now().strftime("%Y-%m-%d")

# ==========================
# API PARAMS
# ==========================

PARAMS = {
    "include_adult": "false",
    "include_video": "false",
    "language": "en-US",
    "sort_by": "primary_release_date.desc",
    "with_original_language": "hi|en",
    "region": "IN",
    "primary_release_date.gte": last_sync,
    "primary_release_date.lte": today_date,
    "vote_count.gte": 1,
    "page": 1
}

# ==========================
# LOAD EXISTING DATA
# ==========================

if os.path.exists(CSV_PATH):

    existing_df = pd.read_csv(CSV_PATH)

    existing_ids = set(existing_df["movie_id"].astype(int))

else:

    existing_df = pd.DataFrame()
    existing_ids = set()

# ==========================
# FIRST REQUEST
# ==========================

response = requests.get(
    BASE_URL,
    headers=HEADERS,
    params=PARAMS
)

response.raise_for_status()

data = response.json()

# TMDB hard limit
total_pages = min(data.get("total_pages", 1), 500)

print(f"Total Pages To Fetch: {total_pages}")

all_movies = []

# ==========================
# FETCH MOVIE DATA
# ==========================

for page in range(1, total_pages + 1):

    PARAMS["page"] = page

    try:

        response = requests.get(
            BASE_URL,
            headers=HEADERS,
            params=PARAMS
        )

        response.raise_for_status()

        page_data = response.json()

        print(f"Fetching Page {page}/{total_pages}")

        # Save raw JSON
        raw_file = (
            f"AI_Agent_Backend/data/movie/raw_data/page_{page}.json"
        )

        with open(raw_file, "w", encoding="utf-8") as f:
            json.dump(
                page_data,
                f,
                ensure_ascii=False,
                indent=4
            )

        movie_results = page_data.get("results", [])

        for movie in movie_results:

            movie_id = movie.get("id")

            if movie_id in existing_ids:
                continue

            cleaned_movie = {
                "movie_id": movie_id,
                "title": movie.get("title", ""),
                "original_title": movie.get("original_title", ""),
                "overview": movie.get("overview", ""),
                "release_date": movie.get("release_date", ""),
                "language": movie.get("original_language", ""),
                "rating": movie.get("vote_average", 0),
                "vote_count": movie.get("vote_count", 0),
                "popularity": movie.get("popularity", 0),
                "genre_ids": ",".join(
                    map(str, movie.get("genre_ids", []))
                ),
                "poster_path": movie.get("poster_path", ""),
                "backdrop_path": movie.get("backdrop_path", ""),
                "adult": movie.get("adult", False)
            }

            all_movies.append(cleaned_movie)

            existing_ids.add(movie_id)

        # Rate limiting
        time.sleep(0.25)

    except Exception as e:

        print(f"Error on page {page}: {e}")

# ==========================
# SAVE DATA
# ==========================

new_df = pd.DataFrame(all_movies)

final_df = pd.concat(
    [existing_df, new_df],
    ignore_index=True
)

final_df = final_df.drop_duplicates(
    subset=["movie_id"]
)

final_df.to_csv(
    CSV_PATH,
    index=False,
    encoding="utf-8"
)

# ==========================
# SAVE LAST SYNC
# ==========================

with open(SYNC_FILE, "w") as f:

    json.dump(
        {
            "last_sync": today_date
        },
        f,
        indent=4
    )

# ==========================
# DONE
# ==========================

print(f"Added {len(new_df)} movies")
print(f"Total movies stored: {len(final_df)}")
print(f"CSV saved to: {CSV_PATH}")