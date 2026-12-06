class Note:
    def __init__(self,title,content):
        self.title=title
        self.content=content
        self.studied=False

    def mark_studied(self):
        self.studied=True

    def show(self):
        print("title: ", self.title)
        print("content: ", self.content)
        print("studied: ", self.studied)



n1=Note("ai","ai is good")
n2=Note("ml","ml is core")

n1.mark_studied()
n1.show()
n2.show()



        