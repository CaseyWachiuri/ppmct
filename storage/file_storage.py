import json
import os
from models import User, Project, Task

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


class FileStorage:
    def __init__(self, data_dir=None):
        self.data_dir = data_dir or DATA_DIR
        os.makedirs(self.data_dir, exist_ok=True)
        self._next_id = {"user": 1, "project": 1, "task": 1}
        self._load_ids()

    def _path(self, kind):
        return os.path.join(self.data_dir, f"{kind}s.json")

    def _load_ids(self):
        ids_path = os.path.join(self.data_dir, "_ids.json")
        if os.path.exists(ids_path):
            with open(ids_path) as f:
                self._next_id.update(json.load(f))

    def _save_ids(self):
        ids_path = os.path.join(self.data_dir, "_ids.json")
        with open(ids_path, "w") as f:
            json.dump(self._next_id, f, indent=2)

    def _next(self, kind):
        nid = self._next_id[kind]
        self._next_id[kind] = nid + 1
        self._save_ids()
        return nid

    def _read(self, kind):
        path = self._path(kind)
        if not os.path.exists(path):
            return []
        with open(path) as f:
            return json.load(f)

    def _write(self, kind, data):
        path = self._path(kind)
        with open(path, "w") as f:
            json.dump(data, f, indent=2)

    def _model_class(self, kind):
        mapping = {"user": User, "project": Project, "task": Task}
        return mapping[kind]

    # --- Generic CRUD ---

    def create(self, kind, obj):
        obj.id = self._next(kind)
        items = self._read(kind)
        items.append(obj.to_dict())
        self._write(kind, items)
        return obj

    def get_all(self, kind):
        items = self._read(kind)
        cls = self._model_class(kind)
        return [cls.from_dict(item) for item in items]

    def get_by_id(self, kind, obj_id):
        items = self._read(kind)
        cls = self._model_class(kind)
        for item in items:
            if item["id"] == obj_id:
                return cls.from_dict(item)
        return None

    def update(self, kind, obj):
        items = self._read(kind)
        for i, item in enumerate(items):
            if item["id"] == obj.id:
                items[i] = obj.to_dict()
                self._write(kind, items)
                return obj
        return None

    def delete(self, kind, obj_id):
        items = self._read(kind)
        new_items = [item for item in items if item["id"] != obj_id]
        if len(new_items) == len(items):
            return False
        self._write(kind, new_items)
        return True

    # --- Domain-specific queries ---

    def get_projects_by_user(self, user_id):
        return [p for p in self.get_all("project") if p.owner_id == user_id]

    def get_tasks_by_project(self, project_id):
        return [t for t in self.get_all("task") if t.project_id == project_id]

    def get_tasks_by_user(self, user_id):
        return [t for t in self.get_all("task") if t.assignee_id == user_id]
