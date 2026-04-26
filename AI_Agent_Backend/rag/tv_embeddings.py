import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer

# ==========================
# LOAD TV DATA
# ==========================

CSV_PATH = (
    "AI_Agent_Backend/data/tv/clean_data/tv_series.csv"
)

df = pd.read_csv(CSV_PATH)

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
    path="AI_Agent_Backend/vector_db/tv_db"
)

collection = client.get_or_create_collection(
    name="tv_series"
)

# ==========================
# CREATE EMBEDDINGS
# ==========================

for index, row in df.iterrows():

    tv_id = str(row["tv_id"])

    text = f"""
    Title: {row['name']}
    Overview: {row['overview']}
    Genres: {row['genre_ids']}
    """

    embedding = model.encode(text).tolist()

    collection.add(
        ids=[tv_id],
        embeddings=[embedding],
        documents=[text],
        metadatas=[{
            "name": row["name"],
            "first_air_date": str(
                row["first_air_date"]
            ),
            "rating": float(row["rating"]),
            "language": str(row["language"])
        }]
    )

    print(f"Embedded: {row['name']}")

print("TV embeddings completed")