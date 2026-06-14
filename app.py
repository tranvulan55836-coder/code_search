from fastapi import FastAPI

from search import search_code

app = FastAPI()

@app.get("/search")
def search(q: str):

    result = search_code(q)

    return result