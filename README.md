# Study Assistant

A Python app to save and manage study notes. It works in two ways: a terminal menu, and a REST API built with FastAPI. Notes are saved in a JSON file.

## Features
- Add a note with a title and content
- Mark a note as studied
- Delete a note
- Search notes by a word in the title or content
- Input checks: no empty fields, no duplicate titles (case-insensitive)
- Notes stay saved after you close the program
- Tests with pytest

## Project structure
```
study-assistant/
  assistant.py        # Note class, notes logic, terminal menu
  api.py              # FastAPI routes
  test_assistant.py   # pytest tests
  pyproject.toml      # dependencies
```

## Setup
1. Install [uv](https://docs.astral.sh/uv/) and Python 3.12 or newer
2. Clone the repo and open the folder:
```
git clone https://github.com/himanshu2462/study-assistant.git
cd study-assistant
uv sync
```

## Run the terminal app
```
uv run assistant.py
```

## Run the API
```
uv run fastapi dev api.py
```
Open http://127.0.0.1:8000/docs to try every route in the browser.

## API routes

| Method | Path | What it does | Status codes |
|---|---|---|---|
| GET | `/notes` | List all notes | 200 |
| GET | `/notes?word=git` | Search notes by a word | 200 |
| GET | `/notes/{title}` | Get one note | 200, 404 |
| POST | `/notes` | Add a note (JSON body: `title`, `content`) | 201, 400, 422 |
| PATCH | `/notes/{title}` | Mark a note as studied | 200, 404 |
| DELETE | `/notes/{title}` | Delete a note | 200, 404 |

Example