import json
from pathlib import Path

FILE = Path(__file__).with_name("tasks.json")

def load_tasks():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding="utf-8"))
    return []

def add_task(task: str) -> str:
    """Save a new task requested by the user."""
    tasks = load_tasks()
    tasks.append(task)

    FILE.write_text(
        json.dumps(tasks, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    return f"Task added: {task}"

def list_tasks() -> str:
    """Display all saved tasks."""
    tasks = load_tasks()

    if not tasks:
        return "No tasks available."

    return "\n".join(
        f"{i + 1}. {task}"
        for i, task in enumerate(tasks)
    )