<div align="center">

# LangGraph Ollama Workflow

**Three small LangGraph examples for learners: a support router, a chatbot that remembers past sessions, and a student evaluation pipeline**

[![Follow @datrisaladi](https://img.shields.io/badge/Follow-@datrisaladi-181717?style=for-the-badge&logo=github)](https://github.com/datrisaladi)
[![Star this repo](https://img.shields.io/badge/Star-this%20repo-e3b341?style=for-the-badge&logo=github)](https://github.com/datrisaladi/langgraph-ollama-workflow)

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-StateGraph-1C3C3C?logo=langchain&logoColor=white)](https://github.com/langchain-ai/langgraph)
[![Ollama](https://img.shields.io/badge/Ollama-qwen2.5%3A0.5b-000000?logo=ollama&logoColor=white)](https://ollama.com/)
[![SQLite](https://img.shields.io/badge/SQLite-checkpointer-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)

[Features](#features) •
[How it works](#how-it-works) •
[Quick start](#quick-start) •
[Usage](#usage) •
[Limitations](#limitations)

</div>

## Overview

This repo shows three common [LangGraph](https://github.com/langchain-ai/langgraph) patterns: conditional routing, saved memory and a fixed pipeline. Each script is separate and builds one `StateGraph`, where a typed state passes through connected nodes. Two scripts use a local Qwen 2.5 model through Ollama, and the third uses no model at all.

> **Bottom line:** all three scripts work without an API key. They are learning examples: the router's department replies are fixed text, and its accuracy has not been measured.

## Features

- `router.py` labels a customer message as `billing`, `technical` or `general` and sends it to the matching department node
- `sql.py` is a chatbot that saves each turn in SQLite and continues the conversation after a restart
- `student.py` turns marks into a grade, feedback, a pass or fail result and a next step, using plain rules

## How it works

```mermaid
flowchart TD
    subgraph router.py
      Q["Customer query"] --> C["classify<br/>Qwen 2.5 via Ollama"]
      C -->|billing| B["billing_agent"]
      C -->|technical| T["technical_agent"]
      C -->|general| G["general_agent"]
    end

    subgraph sql.py
      U["User message"] --> CH["chat_node<br/>Qwen 2.5 via Ollama"]
      CH <--> DB[("memory.db<br/>SqliteSaver")]
    end

    subgraph student.py
      M["Marks"] --> CG["calculate_grade"] --> GF["generate_feedback"] --> RC["result_checker"] --> NS["determine_next_step"]
    end
```

1. **Router:** a prompt with three examples asks the model for one label, and a conditional edge picks the branch. Any other reply counts as `general`.
2. **Chatbot:** the `add_messages` reducer adds each message to the state, and `SqliteSaver` writes the state to `memory.db`. Each thread ID (for example `user_001`) has its own conversation.
3. **Student pipeline:** four nodes run in a fixed order.

### Rules in the student pipeline

| Marks | Grade | Feedback | Next step |
|---|---|---|---|
| 90 and above | A | Excellent | Eligible for scholarship and advanced placement |
| 75 to 89 | B | Good | Good to progress |
| 40 to 74 | C | Need Improvement | Remedial or peer tutoring |
| Below 40 | C, fail | Need Improvement | Re-exam or course retake |

## Quick start

**You need:** Python 3.10 or newer, and [Ollama](https://ollama.com/) installed and running for `router.py` and `sql.py`.

Windows (PowerShell):

```powershell
git clone https://github.com/datrisaladi/langgraph-ollama-workflow.git
cd langgraph-ollama-workflow
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python student.py
ollama pull qwen2.5:0.5b
python router.py
```

macOS / Linux:

```bash
git clone https://github.com/datrisaladi/langgraph-ollama-workflow.git
cd langgraph-ollama-workflow
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python student.py
ollama pull qwen2.5:0.5b
python router.py
```

`student.py` needs no model. It prints the results for two sample students, starting with:

```text
Student Evaluation Result for Tom
-----------------------------------
name: Tom
marks: 75
grade: B
feedback: Good
ispass: True
next_step: Consistent Performance - Good to progress
```

`router.py` then sorts 6 sample queries and prints each reply in a panel.

## Usage

| Command | What it does |
|---|---|
| `python router.py` | Classifies and routes 6 built-in queries |
| `python sql.py` | Starts the chatbot. Enter a thread ID, or press Enter for `user_001`, and type `quit` to stop |
| `python student.py` | Evaluates two built-in students, one pass and one fail |

To continue an earlier chat, run `sql.py` again with the same thread ID.

There are no environment variables. To try another Ollama model, change `ChatOllama(model="qwen2.5:0.5b")` in `router.py` or `sql.py`.

## Project structure

```text
langgraph-ollama-workflow/
├── router.py          Support router with conditional edges
├── sql.py             Chatbot with SQLite memory
├── student.py         Rule-based student pipeline
├── requirements.txt   Python packages
└── memory.db          Saved chats, created by sql.py and ignored by git
```

## Limitations

- The department replies in `router.py` are fixed text. The model only chooses the label.
- The model's reply must match a label exactly, so an answer such as `billing.` with a full stop goes to `general`.
- `qwen2.5:0.5b` is a very small model, so expect some wrong labels and weak chat answers.
- `sql.py` puts the whole conversation into every prompt, so a long chat can go past the model's context limit.
- `memory.db` stores chats as plain, unencrypted data. Anyone who enters a thread ID can continue that chat.
- Queries and marks are written in the code. `router.py` and `student.py` take no input.

## Next steps

- [ ] Replace the fixed department replies with answers from the model
- [ ] Let `student.py` take marks from the user or a file
- [ ] Add a command to list and view saved threads in `sql.py`

## Author

**Datri Saranya Saladi** ([@datrisaladi](https://github.com/datrisaladi)) · [datri.dev](https://datri.dev)

## Acknowledgements

- [LangGraph](https://github.com/langchain-ai/langgraph) and its SQLite checkpointer
- [Qwen 2.5](https://ollama.com/library/qwen2.5), served by [Ollama](https://ollama.com/) through `langchain-ollama`
- [Rich](https://github.com/Textualize/rich) for the terminal output

## License

No license chosen yet. Please ask before reusing it.
