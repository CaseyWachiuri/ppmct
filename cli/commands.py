import sys
from datetime import datetime
from models import User, Project, Task
from storage import FileStorage


class CLI:
    def __init__(self):
        self.store = FileStorage()

    def _print_table(self, title, columns, rows):
        header = " | ".join(columns)
        sep = "-" * len(header)
        print(f"\n{title}")
        print(sep)
        print(header)
        print(sep)
        for row in rows:
            print(" | ".join(str(c) for c in row))
        print(sep)

    def add_user(self):
        name = input("Name: ")
        email = input("Email: ")
        user = User(name=name, email=email)
        self.store.create("user", user)
        print(f"Created user: {user.name}")

    def list_users(self):
        users = self.store.get_all("user")
        if not users:
            print("No users found.")
            return
        rows = [(u.id, u.name, u.email) for u in users]
        self._print_table("Users", ["ID", "Name", "Email"], rows)

    def delete_user(self):
        user_id = int(input("User ID to delete: "))
        if self.store.delete("user", user_id):
            print(f"Deleted user {user_id}.")
        else:
            print(f"User {user_id} not found.")

    def add_project(self):
        name = input("Project name: ")
        description = input("Description: ")
        owner_id = int(input("Owner user ID: "))
        due = input("Due date (YYYY-MM-DD, optional): ").strip()
        if due:
            due = datetime.strptime(due, "%Y-%m-%d").isoformat()
        else:
            due = None
        status = input("Status (planning/active/completed/archived): ").strip() or "planning"
        project = Project(name=name, description=description, owner_id=owner_id,
                          status=status, due_date=due)
        self.store.create("project", project)
        print(f"Created project: {project.name}")

    def list_projects(self):
        projects = self.store.get_all("project")
        if not projects:
            print("No projects found.")
            return
        rows = [(p.id, p.name, p.owner_id, p.status, p.due_date or "") for p in projects]
        self._print_table("Projects", ["ID", "Name", "Owner ID", "Status", "Due Date"], rows)

    def search_projects_by_user(self):
        user_id = int(input("User ID: "))
        projects = self.store.get_projects_by_user(user_id)
        if not projects:
            print(f"No projects found for user {user_id}.")
            return
        print(f"\nProjects for User {user_id}:")
        for p in projects:
            print(f"  [{p.id}] {p.name} - {p.status}")

    def update_project_status(self):
        project_id = int(input("Project ID: "))
        project = self.store.get_by_id("project", project_id)
        if not project:
            print(f"Project {project_id} not found.")
            return
        new_status = input("Status (planning/active/completed/archived): ").strip()
        project.status = new_status
        self.store.update("project", project)
        print(f"Updated project {project_id}.")

    def delete_project(self):
        project_id = int(input("Project ID to delete: "))
        if self.store.delete("project", project_id):
            print(f"Deleted project {project_id}.")
        else:
            print(f"Project {project_id} not found.")

    def add_task(self):
        title = input("Task title: ")
        description = input("Description: ")
        project_id = int(input("Project ID: "))
        assignee = input("Assignee user ID (optional): ").strip()
        assignee_id = int(assignee) if assignee else None
        priority = input("Priority (low/medium/high/critical): ").strip() or "medium"
        due = input("Due date (YYYY-MM-DD, optional): ").strip()
        if due:
            due = datetime.strptime(due, "%Y-%m-%d").isoformat()
        else:
            due = None
        status = input("Status (todo/in_progress/review/done): ").strip() or "todo"
        task = Task(title=title, description=description, project_id=project_id,
                    assignee_id=assignee_id, priority=priority, due_date=due,
                    status=status)
        self.store.create("task", task)
        print(f"Created task: {task.title}")

    def list_tasks(self):
        filter_pid = input("Filter by project ID (optional, press Enter for all): ").strip()
        if filter_pid:
            tasks = self.store.get_tasks_by_project(int(filter_pid))
        else:
            tasks = self.store.get_all("task")
        if not tasks:
            print("No tasks found.")
            return
        rows = [(t.id, t.title, t.project_id, t.assignee_id or "",
                 t.status, t.priority, t.due_date or "") for t in tasks]
        self._print_table("Tasks", ["ID", "Title", "Project ID", "Assignee ID",
                                    "Status", "Priority", "Due Date"], rows)

    def search_tasks_by_user(self):
        user_id = int(input("User ID: "))
        tasks = self.store.get_tasks_by_user(user_id)
        if not tasks:
            print(f"No tasks found for user {user_id}.")
            return
        print(f"\nTasks for User {user_id}:")
        for t in tasks:
            print(f"  [{t.id}] {t.title} - {t.status} ({t.priority})")

    def update_task_status(self):
        task_id = int(input("Task ID: "))
        task = self.store.get_by_id("task", task_id)
        if not task:
            print(f"Task {task_id} not found.")
            return
        new_status = input("Status (todo/in_progress/review/done): ").strip()
        task.status = new_status
        self.store.update("task", task)
        print(f"Updated task {task_id}.")

    def delete_task(self):
        task_id = int(input("Task ID to delete: "))
        if self.store.delete("task", task_id):
            print(f"Deleted task {task_id}.")
        else:
            print(f"Task {task_id} not found.")

    def run(self):
        actions = {
            "1": ("Add user", self.add_user),
            "2": ("List users", self.list_users),
            "3": ("Delete user", self.delete_user),
            "4": ("Add project", self.add_project),
            "5": ("List projects", self.list_projects),
            "6": ("Search projects by user", self.search_projects_by_user),
            "7": ("Update project status", self.update_project_status),
            "8": ("Delete project", self.delete_project),
            "9": ("Add task", self.add_task),
            "10": ("List tasks", self.list_tasks),
            "11": ("Search tasks by user", self.search_tasks_by_user),
            "12": ("Update task status", self.update_task_status),
            "13": ("Delete task", self.delete_task),
            "0": ("Exit", None),
        }

        while True:
            print("\n===== Project Tracker CLI =====")
            for key, (label, _) in actions.items():
                print(f"  {key}. {label}")
            choice = input("Choose an option: ").strip()

            if choice == "0":
                print("Goodbye!")
                break
            action = actions.get(choice)
            if not action:
                print("Invalid choice.")
                continue
            action[1]()
