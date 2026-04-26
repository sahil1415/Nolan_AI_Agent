import os
import chromadb
from sentence_transformers import SentenceTransformer

# ==========================
# BASE PATH
# ==========================

BASE_DIR = os.path.dirname(
    os.path.dirname(__file__)
)

# ==========================
# VECTOR DB PATHS
# ==========================

MOVIE_DB_PATH = os.path.join(
    BASE_DIR,
    "vector_db",
    "movie_db"
)

TV_DB_PATH = os.path.join(
    BASE_DIR,
    "vector_db",
    "tv_db"
)

KAGGLE_DB_PATH = os.path.join(
    BASE_DIR,
    "vector_db",
    "kaggle_db"
)

# ==========================
# LOAD MODEL
# ==========================

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# ==========================
# LOAD DATABASES
# ==========================

movie_client = chromadb.PersistentClient(
    path=MOVIE_DB_PATH
)

tv_client = chromadb.PersistentClient(
    path=TV_DB_PATH
)

kaggle_client = chromadb.PersistentClient(
    path=KAGGLE_DB_PATH
)

movie_collection = movie_client.get_collection("movies")

tv_collection = tv_client.get_collection("tv_series")

kaggle_collection = kaggle_client.get_collection(
    "kaggle_movies_tv"
)

# ==========================
# UNIFIED SEARCH
# ==========================

def unified_search(query, top_k=5):

    query_embedding = model.encode(query).tolist()

    movie_results = movie_collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    tv_results = tv_collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    kaggle_results = kaggle_collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return {
        "movies": movie_results,
        "tv": tv_results,
        "kaggle": kaggle_results
    }