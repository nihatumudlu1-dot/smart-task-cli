import json
from pathlib import Path
from typing import Any


class TaskStorage:
    def __init__(self, file_path: Path) -> None:
        self.file_path = file_path
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            self._write([])

    def _read(self) -> list[dict[str, Any]]:
        return json.loads(self.file_path.read_text(encoding="utf-8"))

    def _write(self, tasks: list[dict[str, Any]]) -> None:
        self.file_path.write_text(
            json.dumps(tasks, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def add_task(self, title: str) -> dict[str, Any]:
        tasks = self._read()
        task = {"id": len(tasks) + 1, "title": title, "done": False}
        tasks.append(task)
        self._write(tasks)
        return task

    def list_tasks(self) -> list[dict[str, Any]]:
        return self._read()
