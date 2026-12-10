import json

notes = []      # the box: will hold Note objects



class Note:                     # one card   i.e: Class
    def __init__(self, title, content, studied=False):
        self.title = title
        self.content = content
        self.studied = studied  # default False, but loading can pass True

    def mark_studied(self):
        self.studied = True

    def show(self):
        print("title:", self.title)
        print("content:", self.content)
        print("studied:", self.studied)


# Outside of the Class

def update_notes():             # save: object -> dictionary -> file
    data = [{"title": n.title, "content": n.content, "studied": n.studied}
            for n in notes]
    with open("notes.json", "w") as f:
        json.dump(data, f)


def load_notes():               # load: file -> dictionary -> object
    global notes
    try:
        with open("notes.json", "r") as f:
            data = json.load(f)
        notes = []
        for d in data:
            notes.append(Note(d["title"], d["content"], d["studied"]))
    except FileNotFoundError , json.JSONDecodeError :
        pass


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



def main():
    
    load_notes()

    while True:
        print("\n--- NOTES ---")
        print("1. Add note")
        print("2. Mark note as studied")
        print("3. Show one note")
        print("4. Delete note")
        print("5. Show all notes")
        print("6. Exit")
        print("7. To search notes with any words similar to your notes")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter note title: ")
            content = input("Enter note content: ")
            error = note_add(title, content)
            if error:
                print(error)
            else:
                print("Note added")

        elif choice == "2":
            title = input("Enter title that has been studied: ")
            note = find_note(title)
            if note is None:
                print("No such note")
            else:
                note.mark_studied()
                update_notes()

        elif choice == "3":
            title = input("Enter title you want to see: ")
            note = find_note(title)
            if note is None:
                print("No such note")
            else:
                note.show()

        elif choice == "4":
            title = input("Enter title you want to delete: ")
            delete_note(title)

        elif choice == "5":
            show_full_notes()

        elif choice == "6":
            print("Bye!")
            break

        elif choice == "7":
            word = input("Enter word to search: ")
            search_notes(word)

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()



