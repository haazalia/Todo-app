class Task:

    def __init__(self, title, deadline=""):
        self.title = title
        self.deadline = deadline

    def to_string(self):
        return f"{self.title}|{self.deadline}" 