from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import assistant 

app = FastAPI()
assistant.load_notes()

def note_to_dict(note):
    return {"title": note.title, "content": note.content, "studied": note.studied}

@app.get("/notes")
def get_notes():
    return [note_to_dict(n) for n in assistant.notes]

# @app.get("/notes/{title}")
# def get_note(title:str):
#     note=assistant.find_note(title)
#     if note is None:
#         raise HTTPException(status_code=404, detail="Note not found")

#     return note_to_dict(note)

# @app.get("/notess")
# def search(title:str):
#     note=assistant.find_note(title)
#     if note is None:
#         raise HTTPException(status_code=404, detail="Note not found")

#     return note_to_dict(note)



#-> /notes gives word = "", so you get all notes.
#-> /notes?word=git gives word = "git", so you get only matches.
@app.get("/notes")
def get_notes(word: str = ""):
    if word.strip() == "":
        return [note_to_dict(n) for n in assistant.notes]     # no word: everything
    results = assistant.search(word)
    return [note_to_dict(n) for n in results]


class NoteIn(BaseModel):
    title: str
    content: str

@app.post("/notes", status_code=201)
def create_note(note:NoteIn):
    error =assistant.note_add(note.title, note.content)
    if(error):
        raise HTTPException(status_code=400, detail=error)
    return {"message": "Note added"}

# NoteIn says what a valid body looks like. 
# If someone sends no title, or sends a number, FastAPI rejects it with a 422 before your code runs.
# note_add already returns an error message or None, so you reuse it. 
# A returned error becomes a 400 (bad request).
# status_code=201 means "Created", the correct code for a successful POST.

@app.delete("/notes/{title}")
def delete_note(title:str):
    note=assistant.find_note(title)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    assistant.delete_note(title)
    return {"message": "Note deleted"}

@app.patch("/notes/{title}")
def update(title:str):
    note=assistant.find_note(title)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    note.mark_studied()
    assistant.update_notes()
    return note_to_dict(note)

   





