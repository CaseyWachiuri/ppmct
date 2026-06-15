from datetime import datetime


class User:
    def __init__(self, name, email, id=None, created_at=None):
        self.id = id
        self.name = name
        self.email = email
        self.created_at = created_at or datetime.now().isoformat()

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            name=data["name"],
            email=data["email"],
            created_at=data["created_at"],
        )
