import streamlit as st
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

st.title("Rick Agent")
st.caption("Your intelligent personal assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("New Chat"):
    st.session_state.messages = []

for msg in st.session_state.messages:
    if msg["role"] in ["user", "assistant"]:
        if msg.get("content"):
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

if question := st.chat_input("How can I help you?"):

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    try:
        messages = [
            {"role": "system", "content":
             "Only add tasks when explicitly requested."}
        ] + st.session_state.messages

        response = ollama.chat(
            model="qwen3:1.7b",
            messages=messages,
            tools=list(tools.values())
        )

        if response.message.tool_calls:
            messages.append(response.message)

            for call in response.message.tool_calls:
                name = call.function.name

                if name in tools:
                    result = tools[name](
                        **call.function.arguments
                    )

                    messages.append({
                        "role": "tool",
                        "tool_name": name,
                        "content": str(result)
                    })

            response = ollama.chat(
                model="qwen3:1.7b",
                messages=messages
            )

        st.session_state.messages.append({
            "role": "assistant",
            "content": response.message.content
        })

        st.rerun()

    except Exception as e:
        st.error(f"Something went wrong: {e}")
        st.warning("Check saved tasks before retrying.")