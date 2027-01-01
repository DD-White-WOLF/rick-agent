import ollama
from datetime import datetime
from task_tools import add_task, list_tasks

def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b

def get_current_time() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("%d-%m-%Y %I:%M %p")

tools = {
    "multiply": multiply,
    "get_current_time": get_current_time,
    "add_task": add_task,
    "list_tasks": list_tasks
}

while True:
    question = input("\nYou: ")

    if question.lower() == "bye":
        break

    messages = [{"role": "user", "content": question}]

    response = ollama.chat(
        model="qwen3:1.7b",
        messages=messages,
        tools=list(tools.values())
    )

    messages.append(response.message)

    if response.message.tool_calls:
        for call in response.message.tool_calls:
            name = call.function.name

            if name in tools:
                result = tools[name](**call.function.arguments)

                print("Tool used:", name)

                messages.append({
                    "role": "tool",
                    "tool_name": name,
                    "content": str(result)
                })

        response = ollama.chat(
            model="qwen3:1.7b",
            messages=messages
        )

    print("AI:", response.message.content)