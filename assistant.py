
from models import Note
# from storage import JsonStorage
from storage import SqliteStorage

storage=SqliteStorage("notes.db")
# storage = JsonStorage("notes.json")
notes = []

def update_notes():
    storage.save([n.to_dict() for n in notes])


def load_notes():               
    global notes
    notes=[Note.from_dict(d) for d in storage.load()]


def note_add(title, content):
    title = title.strip()
    content = content.strip()

    if title == "":
        return "Title cannot be empty"
    if content == "":
        return "Content cannot be empty"
    if find_note(title) is not None:
        return "Title already exists"

    notes.append(Note(title, content))
    update_notes()
    return None            # None means success


def find_note(title):           # returns the card, or None if not found 
    for note in notes:
        if note.title.lower() == title.lower():
            return note
    return None

def search_notes(word):
    found=False
    if word.strip() == "":
        print("Enter a word"); return
    
    for note in notes:
        word=word.lower()
        if word in note.title.lower() or word in note.content.lower():
            note.show()
            found = True

    if not found:
        print("No such Notes")
        return found

    else:
        return found



def show_full_notes():
    for number, note in enumerate(notes, start=1):
        print("Number:", number)
        note.show()
        print()


def delete_note(title):
    global notes
    found = False
    temp = []
    for note in notes:
        if note.title.lower() != title.lower():
            temp.append(note)
        else:
            found = True
    notes = temp
    if not found:
        print("No such note")
    update_notes()

def search(word):
    word = word.lower()
    return [n for n in notes
            if word in n.title.lower() or word in n.content.lower()]


