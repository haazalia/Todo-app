import os
from models import Task

FILE_PATH = "tasks.txt"

class TaskService:

    def __init__(self):          
        self.tasks = self.load_tasks()
        if not self.tasks:
            self._init_default_tasks()

    def _init_default_tasks(self):   
        defaults = [
            Task("Tugas PBO", "20 April 2026 - 27 April 2026"),
            Task("Tugas Kecerdasan Buatan", "16 April 2026 - 30 April 2026"),
            Task("Tugas AI Robotik", "12 April 2026 - 27 April 2026"),
        ]
        self.tasks = defaults
        self.save_tasks()        

    def load_tasks(self):
        if not os.path.exists(FILE_PATH):
            return []

        with open(FILE_PATH, "r") as file:
            lines = file.read().splitlines()
            tasks = []
            for line in lines:
                if "|" in line:
                    title, deadline = line.split("|", 1)
                    tasks.append(Task(title, deadline))
                elif line.strip():
                    tasks.append(Task(line))
            return tasks 

    def save_tasks(self):
        with open(FILE_PATH, "w") as file:
            for task in self.tasks:
                file.write(task.to_string() + "\n")

    def add_task(self, title, deadline=""):
        task = Task(title, deadline)
        self.tasks.append(task)
        self.save_tasks()

    def get_all(self):
        return self.tasks

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
            self.save_tasks()