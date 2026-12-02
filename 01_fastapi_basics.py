"""Stage 1a - FastAPI basics. Run: uvicorn 01_fastapi_basics:app --reload
Then open http://127.0.0.1:8000/docs and try each endpoint.

Covers the 4 things you use in every API:
  1. path parameters    /hello/{name}
  2. query parameters   /add?a=2&b=3
  3. request bodies     POST /notes  (validated by Pydantic)
  4. errors             404 with HTTPException
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="FastAPI basics")


@app.get("/")
def root():
    return {"message": "Hello! Go to /docs"}


# 1. Path parameter: part of the URL
@app.get("/hello/{name}")
def hello(name: str):
    return {"greeting": f"Hello, {name}"}


# 2. Query parameters: ?a=2&b=3. Type hints = automatic validation.
@app.get("/add")
def add(a: int, b: int = 0):
    return {"result": a + b}


# 3. Request body: Pydantic model defines the JSON shape
class Note(BaseModel):
    title: str
    body: str
    tags: list[str] = []


NOTES: list[Note] = []  # in-memory "database", resets on restart


@app.post("/notes", status_code=201)
def create_note(note: Note):
    NOTES.append(note)
    return {"id": len(NOTES) - 1, "note": note}


@app.get("/notes")
def list_notes():
    return NOTES


# 4. Errors: return proper HTTP status codes
@app.get("/notes/{note_id}")
def get_note(note_id: int):
    if note_id < 0 or note_id >= len(NOTES):
        raise HTTPException(status_code=404, detail="Note not found")
    return NOTES[note_id]
