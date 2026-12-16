from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime

from database import Database

app = FastAPI()
db = Database()

class NoteCreate(BaseModel):
    text: str

@app.get("/")
def read_root():
    return {"message": "Привет, это мой первый API!"}

@app.get("/notes")
def get_notes():
    notes = db.get_all_notes()
    return [dict(note) for note in notes]

@app.post("/notes")
def create_note(note: NoteCreate):
    if not note.text.strip():
        raise HTTPException(status_code=400, detail="Текст заметки не может быть пустым")
    created_at = datetime.now().isoformat()
    new_id = db.add_note(note.text.strip(), created_at)
    return {"id": new_id, "text": note.text.strip(), "created_at": created_at}

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    deleted = db.delete_note(note_id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Заметка не найдена")
    return {"message":f"Заметка с id={note_id} удалена"}
