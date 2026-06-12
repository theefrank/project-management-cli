from models.person import Person

class User(Person):
    """
    Represents a system user.
    """

    user_counter = 1

    def __init__(self, name, email):
        super().__init__(name, email)

        self.id = User.user_counter
        User.user_counter += 1

        self.projects = []

    @property
    def project_count(self):
        return len(self.projects)

    def add_project(self, project):
        self.projects.append(project)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [project.to_dict() for project in self.projects]
        }

    def __str__(self):
        return f"{self.name} ({self.email})"