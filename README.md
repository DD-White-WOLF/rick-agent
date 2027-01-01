# Rick Agent — Local AI Personal Assistant

An AI-powered personal assistant that uses
LLM tool calling to execute real-world tasks.

## Features

- Automatic tool selection
- Calculator functionality
- Date and time retrieval
- Task creation and retrieval
- Persistent JSON storage
- Conversational memory
- Error handling
- Tool-selection evaluation
- Local inference without paid APIs

## Technology Stack

- Python
- Ollama
- Qwen3 1.7B
- Streamlit
- JSON

## Architecture

User Request → LLM → Tool Selection
→ Function Execution → Tool Result → AI Response

## Installation

Install Python and Ollama, then run:

```bash
pip install -r requirements.txt
ollama pull qwen3:1.7b
python -m streamlit run app.py
```

## Evaluation

```bash
python evaluate.py
```

The evaluation measures tool-selection accuracy.

## Limitations

- Small models may select incorrect tools.
- Conversation memory is session-based.
- Designed for local, single-user operation.

## Application Demo

### Calculator
![Calculator](demo-1.png.png)

### Task Management
![Task Management](demo-2.png.png)

## Author

Durniber Debnath
