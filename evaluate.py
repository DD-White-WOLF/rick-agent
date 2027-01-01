import ollama
from task_tools import add_task, list_tasks

def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b

def get_current_time() -> str:
    """Get the current date and time."""
    return ""

tools = [
    multiply,
    get_current_time,
    add_task,
    list_tasks
]

tests = [
    ("Multiply 25 by 12", "multiply"),
    ("What time is it?", "get_current_time"),
    ("Add a task to study Python", "add_task"),
    ("Show my tasks", "list_tasks"),
    ("Hello, how are you?", "none")
]

passed = 0

for question, expected in tests:

    response = ollama.chat(
        model="qwen3:1.7b",
        messages=[
            {"role": "user", "content": question}
        ],
        tools=tools
    )

    calls = response.message.tool_calls or []

    actual = [c.function.name for c in calls]
    target = [] if expected == "none" else [expected]

    if actual == target:
        print("PASS:", question)
        passed += 1
    else:
        print("FAIL:", question, actual)

print("Accuracy:", passed / len(tests) * 100, "%")