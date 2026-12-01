from dataclasses import dataclass
import json

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    done: bool = False
    def __post_init__(self):
        self.title = self.title.strip()
        self.description = self.description.strip()
        if not self.title:
            raise ValueError("Task title cannot be empty.")


class TodoManager:
    def __init__(self, file_name: str = "tasks.json")->None:
        self.file_name = file_name
        self.tasks = self.load_tasks()

    def load_tasks(self):
        try:
            with open(self.file_name,"r", encoding = "utf-8") as f:
                tasks_data = json.load(f)
                return[Task(**task) for task in tasks_data]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_tasks(self)->None:
        with open (self.file_name, "w", encoding="utf-8") as f:
            json.dump([task.__dict__ for task in self.tasks], f)

    def add_task(self, title:str, description:str = "")-> Task:
        new_id = 1 if not self.tasks else max(task.id for task in self.tasks) + 1
        new_task = Task(id=new_id, title=title, description=description)
        self.tasks.append(new_task)
        self.save_tasks()
        return new_task
    def complete_task(self, task_id:int)-> bool:
        for task in self.tasks:
            if task.id == task_id:
                task.done = True
                self.save_tasks()
                return True
        return False
    def delete_task(self, task_id:int)-> bool:
        initial_count = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.id != task_id]
        if len(self.tasks) < initial_count:
            self.save_tasks()
            return True
        return False