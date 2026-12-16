# Study Assistant

A small app to save study notes, mark them as studied, delete them and search them.
It works in two ways: a **terminal menu** and a **REST API** built with FastAPI.
Notes are stored in a **SQLite** database.

## Features

- Add a note (title and content). Titles must be unique, and case does not matter (`Git` and `git` are the same note).
- Mark a note as studied.
- Show one note, or show all notes.
- Search notes by a word in the title or the content.
- Delete a note.
- Notes are saved, so they are still there after you restart the app.

## Project structure

| File | What it does |
|------|--------------|
| `models.py` | The `Note` class (title, content, studied) |
| `storage.py` | Saving and loading: `NoteStorage` (abstract class), `JsonStorage`, `SqliteStorage` |
| `assistant.py` | The note logic: add, find, delete, search, load and save |
| `main.py` | The terminal menu |
| `api.py` | The FastAPI routes |
| `test_assistant.py` | The pytest tests |

## How it is built

```
main.py / api.py      <- user interface (menu or HTTP)
        |
   assistant.py       <- note logic
        |
    models.py         <- Note class
        |
    storage.py        <- SqliteStorage (or JsonStorage)
```

Each layer only talks to the layer below it. `NoteStorage` is an abstract class, so
`JsonStorage` and `SqliteStorage` are interchangeable. Changing the storage is a
one-line change in `assistant.py`:

```python
storage = SqliteStorage("notes.db")
```

## Run it

Install [uv](https://docs.astral.sh/uv/), then in the project folder:

**Terminal menu**

```
uv run main.py
```

**API**

```
uv run fastapi dev api.py
```

Then open `http://127.0.0.1:8000/docs` to try every route in the browser.

**Tests**

```
uv run pytest
```

Every test runs against both `JsonStorage` and `SqliteStorage`, using a temporary folder, so your real notes are never touched.

## API routes

| Method | Route | What it does | Success | Errors |
|--------|-------|--------------|---------|--------|
| GET | `/notes` | List all notes | 200 | |
| GET | `/notes?word=git` | Search notes by a word | 200 | |
| GET | `/notes/{title}` | Get one note | 200 | 404 not found |
| POST | `/notes` | Add a note. Body: `{"title": "...", "content": "..."}` | 201 | 400 title exists or empty, 422 bad body |
| PATCH | `/notes/{title}` | Mark a note as studied | 200 | 404 not found |
| DELETE | `/notes/{title}` | Delete a note | 200 | 404 not found |

Example:

```
POST /notes
{"title": "Git", "content": "version control"}
```

## What I learned

- OOP: classes, encapsulation, abstraction (abstract base class), inheritance, polymorphism
- Splitting code into modules, and keeping each layer separate
- SQLite with Python: `?` placeholders (they stop SQL injection), `with` for transactions, one connection per call
- FastAPI: routes, path and query parameters, Pydantic body checks, correct status codes
- Testing with pytest: fixtures, `tmp_path`, running the same tests on two storages
- Git: branches, merge, `.gitignore`

## Next steps

- Users and tags tables (SQL joins)
- PostgreSQL
- Login and tokens
- AI features: summaries and question answering over my notes (LLM and RAG)