import chromadb

from embedder import get_embedding

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    "codebase"
)

def search_code(query):

    query_embedding = get_embedding(
        query
    )

    result = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    return result