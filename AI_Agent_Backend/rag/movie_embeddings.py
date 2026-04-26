import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer

# ==========================
# LOAD DATA
# ==========================

CSV_PATH = "AI_Agent_Backend/data/movie/clean_data/movies.csv"

df = pd.read_csv(CSV_PATH)

# ==========================
# LOAD EMBEDDING MODEL
# ==========================

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# ==========================
# CREATE CHROMA CLIENT
# ==========================

client = chromadb.PersistentClient(
    path="AI_Agent_Backend/vector_db/movie_db"
)

collection = client.get_or_create_collection(
    name="movies"
)

# ==========================
# CREATE EMBEDDINGS
# ==========================

for index, row in df.iterrows():

    movie_id = str(row["movie_id"])

    text = f"""
    Title: {row['title']}
    Overview: {row['overview']}
    Genre: {row['genre_ids']}
    """

    embedding = model.encode(text).tolist()

    collection.add(
        ids=[movie_id],
        embeddings=[embedding],
        documents=[text],
        metadatas=[{
            "title": row["title"],
            "release_date": str(row["release_date"]),
            "rating": float(row["rating"]),
            "language": str(row["language"])
        }]
    )

    print(f"Embedded: {row['title']}")

print("Movie embeddings completed")