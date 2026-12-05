from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Notes API")
NOTES: dict[int, str] = {}


class NoteIn(BaseModel):
    text: str = Field(min_length=1, max_length=500)


class NoteOut(BaseModel):
    id: int
    text: str
    words: int


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/notes", response_model=NoteOut, status_code=201)
def create_note(note: NoteIn) -> NoteOut:
    note_id = len(NOTES) + 1
    NOTES[note_id] = note.text
    return NoteOut(id=note_id, text=note.text, words=len(note.text.split()))


@app.get("/notes/{note_id}", response_model=NoteOut)
def get_note(note_id: int) -> NoteOut:
    if note_id not in NOTES:
        raise HTTPException(status_code=404, detail="note not found")
    text = NOTES[note_id]
    return NoteOut(id=note_id, text=text, words=len(text.split()))
