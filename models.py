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

    def to_dict(self):
        return {"title": self.title, "content": self.content, "studied": self.studied}

    @classmethod
    def from_dict(cls, d):
        return cls(d["title"], d.get("content", ""), bool(d.get("studied", False)))

