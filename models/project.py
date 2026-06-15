from datetime import datetime


class Project:
    def __init__(self, name, description, owner_id, status="planning",
                 due_date=None, id=None, created_at=None):
        self.id = id
        self.name = name
        self.description = description
        self.owner_id = owner_id
        self.status = status
        self.due_date = due_date
        self.created_at = created_at or datetime.now().isoformat()

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "owner_id": self.owner_id,
            "status": self.status,
            "due_date": self.due_date,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            name=data["name"],
            description=data["description"],
            owner_id=data["owner_id"],
            status=data.get("status", "planning"),
            due_date=data.get("due_date"),
            created_at=data.get("created_at"),
        )
