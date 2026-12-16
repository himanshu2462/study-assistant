import assistant

def main():
    
    assistant.load_notes()

    while True:
        print("\n--- NOTES ---")
        print("1. Add note")
        print("2. Mark note as studied")
        print("3. Show one note")
        print("4. Delete note")
        print("5. Show all notes")
        print("6. To search notes with any words similar to your notes")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter note title: ").strip()
            content = input("Enter note content: ").strip()

            if not title or not content:
                print("Error: Title and content cannot be empty or just spaces.")
            else:
                error = assistant.note_add(title, content)
                if error:
                    print(error)
                else:
                    print("Note added")

        elif choice == "2":
            title = input("Enter title that has been studied: ")
            note = assistant.find_note(title)
            if note is None:
                print("No such note")
            else:
                print("Marked as studied")
                note.mark_studied()
                assistant.update_notes()

        elif choice == "3":
            title = input("Enter title you want to see: ")
            note = assistant.find_note(title)
            if note is None:
                print("No such note")
            else:
                note.show()

        elif choice == "4":
            title = input("Enter title you want to delete: ")
            assistant.delete_note(title)

        elif choice == "5":
            assistant.show_full_notes()

        elif choice == "6":
            word = input("Enter word to search: ")
            assistant.search_notes(word)

        elif choice == "7":
            print("Bye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()



