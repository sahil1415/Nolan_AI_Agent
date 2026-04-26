import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer

# ==========================
# LOAD KAGGLE DATA
# ==========================

CSV_PATH = "AI_Agent_Backend/data/kaggle/TMDB_Movies_TV.csv"

df = pd.read_csv(CSV_PATH)

print(f"Rows Loaded: {len(df)}")

# ==========================
# LOAD EMBEDDING MODEL
# ==========================

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# ==========================
# CREATE VECTOR DB
# ==========================

client = chromadb.PersistentClient(
    path="AI_Agent_Backend/vector_db/kaggle_db"
)

collection = client.get_or_create_collection(
    name="kaggle_movies_tv"
)

# ==========================
# OPTIONAL CLEANING
# ==========================

df = df.fillna("")

# ==========================
# CREATE EMBEDDINGS
# ==========================

for index, row in df.iterrows():

    try:

        item_id = str(index)

        title = str(row.get("title", ""))

        overview = str(row.get("overview", ""))

        genres = str(row.get("genres", ""))

        media_type = str(row.get("media_type", ""))

        text = f"""
        Title: {title}
        Overview: {overview}
        Genres: {genres}
        Type: {media_type}
        """

        embedding = model.encode(text).tolist()

        collection.add(
            ids=[item_id],
            embeddings=[embedding],
            documents=[text],
            metadatas=[{
                "title": title,
                "genres": genres,
                "media_type": media_type
            }]
        )

        print(f"Embedded: {title}")

    except Exception as e:

        print(f"Error row {index}: {e}")

print("Kaggle embeddings completed")