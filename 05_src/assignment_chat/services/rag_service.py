import os
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "ontario_schedule_notes.txt")
DB_DIR = os.path.join(BASE_DIR, "chroma_db")
COLLECTION_NAME = "ontario_schedule"

def get_collection():
    client = chromadb.PersistentClient(path=DB_DIR)

    embedding_function = SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=embedding_function
    )

    return collection

def build_database():
    collection = get_collection()

    if collection.count() == 0:
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            text = f.read()

        chunks = [line.strip() for line in text.split("\n") if line.strip()]
        ids = [f"id_{i}" for i in range(len(chunks))]

        collection.add(documents=chunks, ids=ids)

    return collection

def semantic_search(query: str):
    collection = build_database()

    results = collection.query(
        query_texts=[query],
        n_results=3
    )

    documents = results.get("documents", [[]])[0]

    if not documents:
        return "No relevant Ontario schedule information found."

    return "Relevant Ontario schedule information:\n" + "\n".join(
        [f"- {doc}" for doc in documents]
    )