import json
notes = []

def load_notes():
    global notes
    try:
        with open("notes.json", "r") as f:
            notes=(json.load(f))

    except FileNotFoundError:
        pass 


def update_notes():
     
    with open("notes.json", "w") as f:
        json.dump(notes,f)



def note_add(title,content):
    notes.append({"title":title,"content":content,"studied":False})
    update_notes()
    

def mark_note_as_completed(title):
    b=False
    for note in notes:
        if note["title"]==title:
            note["studied"]=True
            b=True

    if b==False:
        print("No such notes left")

    update_notes()


def remove_completed_note():
    global notes
    temp=[]
    for note in notes:
            if note["studied"]==False:
                temp.append(note)
    notes=temp            #2nd method
    update_notes()
    
    # tasks.clear()           /** 1st method **/
    # tasks.extend(temp)

def note_show():
    for number,note in enumerate(notes,start=1):
        print ("Notes No.: ",number)
        print("Title: ",note["title"])
        print("Content: ",note["content"])
        print("Studied: ",note["studied"])



load_notes()

while(True):
    print("\n--- NOTES ---")
    print("1. Add notes")
    print("2. Mark notes as completed studied")
    print("3. Remove studied notes")
    print("4. Show notes with title")
    print("5. Exit")

    choice=input("Choose: ")
    if(choice=="1"):
        title=input("Enter notes title: ")
        content=input("Enter content of the notes: ")
        note_add(title,content)

    elif(choice=="2"):
        title=input("Enter notes which has been completed: ")
        mark_note_as_completed(title)

    elif(choice=="3"):
        remove_completed_note()

    elif(choice=="4"):
        note_show()

    elif choice == "5":
        print("Bye!")
        break

    else:
        print("Invalid Choice")




