from models.task import Task

class Project:
    """
    Represents a project.
    """

    project_counter = 1

    def __init__(self, title, description, due_date):
        self.id = Project.project_counter
        Project.project_counter += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self, title, assigned_to):
        task = Task(title, assigned_to)
        self.tasks.append(task)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [task.to_dict() for task in self.tasks]
        }

    def __str__(self):
        return f"{self.title} - Due: {self.due_date}"