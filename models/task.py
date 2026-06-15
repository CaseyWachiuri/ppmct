from datetime import datetime


class Task:
    def __init__(self, title, description, project_id, status="todo",
                 priority="medium", assignee_id=None, due_date=None,
                 id=None, created_at=None):
        self.id = id
        self.title = title
        self.description = description
        self.project_id = project_id
        self.status = status
        self.priority = priority
        self.assignee_id = assignee_id
        self.due_date = due_date
        self.created_at = created_at or datetime.now().isoformat()

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "project_id": self.project_id,
            "status": self.status,
            "priority": self.priority,
            "assignee_id": self.assignee_id,
            "due_date": self.due_date,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            title=data["title"],
            description=data["description"],
            project_id=data["project_id"],
            status=data.get("status", "todo"),
            priority=data.get("priority", "medium"),
            assignee_id=data.get("assignee_id"),
            due_date=data.get("due_date"),
            created_at=data.get("created_at"),
        )
