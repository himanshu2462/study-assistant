import pytest

import assistant
from models import Note
from storage import JsonStorage, SqliteStorage


@pytest.fixture(params=["json", "sqlite"], autouse=True)
def fresh_storage(request, tmp_path):
    if request.param == "json":
        assistant.storage = JsonStorage(str(tmp_path / "notes.json"))
    else:
        assistant.storage = SqliteStorage(str(tmp_path / "notes.db"))
    assistant.notes = []


def test_add_note_success():
    assert assistant.note_add("Git", "text") is None
    assert len(assistant.notes) == 1


def test_add_duplicate_title():
    assistant.note_add("Git", "text")
    assert assistant.note_add("Git", "text") == "Title already exists"


def test_add_empty_title():
    assert assistant.note_add("", "text") == "Title cannot be empty"


def test_search_no_match():
    assert assistant.search_notes("Gitt") is False


def test_search_ignores_case():
    assistant.note_add("Git", "text")
    assert assistant.search_notes("GiT") is True


def test_new_note_is_not_studied():
    assert Note("Git", "version control").studied is False


def test_mark_studied():
    note = Note("Git", "version control")
    note.mark_studied()
    assert note.studied is True


def test_find_note_missing_returns_none():
    assert assistant.find_note("nothing") is None


def test_delete_note_ignores_case():
    assistant.note_add("Git", "text")
    assistant.delete_note("git")
    assert assistant.find_note("Git") is None


def test_note_dict_round_trip():
    d = {"title": "Git", "content": "vc", "studied": True}
    assert Note.from_dict(d).to_dict() == d


def test_notes_survive_reload():
    assistant.note_add("Git", "text")
    assistant.notes = []              # forget everything in memory
    assistant.load_notes()            # read it back from storage
    assert assistant.find_note("Git") is not None