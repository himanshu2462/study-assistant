import assistant
from assistant import Note, find_note



def test_add_note(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assistant.notes = []
    result = assistant.note_add("Git", "text")
    assert result is None
   

def test_add_note_which_is_already_present(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assistant.notes = []
    assistant.note_add("Git", "text")
    result = assistant.note_add("Git", "text")
    assert result == "Title already exists"

def test_add_note_which_has_empty_title(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assistant.notes = []
    result = assistant.note_add("", "text")
    assert result == "Title cannot be empty"

def test_find_note_which_is_not_present(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assistant.notes = []
    result=assistant.search_notes("Gitt")
    print(result)
    assert result is False

def test_find_note_which_is_present(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assistant.notes = []
    assistant.note_add("Git", "text")
    result=assistant.search_notes("GiT")
    print(result)
    assert result is True



    # assert result is None
    # assert len(assistant.notes) == 1


def test_new_note_is_not_studied():
    note = Note("Git", "version control")
    assert note.studied is False


def test_mark_studied():
    note = Note("Git", "version control")
    note.mark_studied()
    assert note.studied is True


def test_find_note_missing_returns_none():
    assistant.notes = []
    assert find_note("nothing") is None