import chromadb

from parser import load_code_files
from embedder import get_embedding

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    "codebase"
)

files = load_code_files("./data/repo")

for idx, item in enumerate(files):

    embedding = get_embedding(
        item["code"]
    )

    collection.add(
        ids=[str(idx)],
        embeddings=[embedding],
        documents=[item["code"]],
        metadatas=[
            {
                "path": item["path"]
            }
        ]
    )

print("Index Finished")