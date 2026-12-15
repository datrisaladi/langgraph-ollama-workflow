<div align="center">

# LangGraph Ollama Workflow

**Three stateful LangGraph workflows (an LLM-based support router, a chatbot whose memory is saved in SQLite, and a rule-based student evaluation pipeline), running on a local Qwen 2.5 model through Ollama.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://github.com/datrisaladi/langgraph-ollama-workflow)
[![LangGraph](https://img.shields.io/badge/LangGraph-StateGraph-1C3C3C?logo=langchain&logoColor=white)](https://github.com/datrisaladi/langgraph-ollama-workflow)
[![Ollama](https://img.shields.io/badge/Ollama-qwen2.5%3A0.5b-000000?logo=ollama&logoColor=white)](https://github.com/datrisaladi/langgraph-ollama-workflow)
[![SQLite](https://img.shields.io/badge/SQLite-checkpointer-003B57?logo=sqlite&logoColor=white)](https://github.com/datrisaladi/langgraph-ollama-workflow)
[![Rich](https://img.shields.io/badge/Rich-CLI-4B8BBE)](https://github.com/datrisaladi/langgraph-ollama-workflow)

</div>

---

## Overview

This repository explores the main patterns in [LangGraph](https://github.com/langchain-ai/langgraph) through three small, self-contained workflows. Each one is a `StateGraph`: a typed state object passed through nodes that are connected by fixed or conditional edges.

- **Conditional routing**: an LLM reads a customer message, labels it, and the graph sends it down the matching branch.
- **Persistent memory**: a chatbot saves every turn to SQLite with LangGraph's `SqliteSaver` checkpointer, so a conversation continues across restarts. Each thread ID keeps its own conversation.
- **Deterministic pipelines**: a linear graph with no LLM calls that turns a student's marks into a grade, feedback, a pass/fail result and a recommended next step.

Every LLM call goes to a local `qwen2.5:0.5b` model through Ollama, so no API keys are needed.

## Features

### 1. Customer Support Router (`router.py`)
- Classifies each message as `billing`, `technical` or `general` using a few-shot prompt
- Falls back to `general` if the model returns anything unexpected
- Uses conditional edges to route each message to the matching department node
- Runs 6 sample queries and prints each response in a Rich panel

### 2. Persistent Chat Memory (`sql.py`)
- Interactive chatbot built on a `messages` state that uses the `add_messages` reducer
- Saves every state update to `memory.db` through `SqliteSaver`
- Keeps a separate conversation for each thread ID (for example `user_001` or `user_002`); reconnecting to a thread brings back its history

### 3. Student Evaluation Pipeline (`student.py`)
- A four-node linear graph: `calculate_grade` → `generate_feedback` → `result_checker` → `determine_next_step`
- Recommends a next step such as a scholarship, remedial tutoring or a re-exam
- Runs two built-in examples: a student who passes and one who fails

## Architecture

```mermaid
flowchart TD
    subgraph router.py
      Q[Customer query] --> C[classify<br/>Qwen 2.5 via Ollama]
      C -->|billing| B[billing_agent]
      C -->|technical| T[technical_agent]
      C -->|general| G[general_agent]
    end

    subgraph sql.py
      U[User message] --> CH[chat_node<br/>Qwen 2.5 via Ollama]
      CH <--> DB[(memory.db<br/>SqliteSaver)]
    end

    subgraph student.py
      M[Marks] --> CG[calculate_grade] --> GF[generate_feedback] --> RC[result_checker] --> NS[determine_next_step]
    end
```

## Tech Stack

- **Language:** Python 3.10+
- **Orchestration:** LangGraph (`StateGraph`, conditional edges, `add_messages`)
- **Persistence:** `langgraph-checkpoint-sqlite` (`SqliteSaver`) with SQLite
- **LLM:** Ollama `qwen2.5:0.5b` via `langchain-ollama`
- **Terminal UI:** Rich

## Project Structure

```text
langgraph-ollama-workflow/
├── router.py          # LLM-based customer support router with conditional edges
├── sql.py             # Chatbot with SQLite checkpoint memory, one conversation per thread
├── student.py         # Rule-based student evaluation pipeline
├── requirements.txt   # Python dependencies
├── .gitignore         # Ignores venv/ and memory.db
└── README.md
```

`memory.db` is created the first time you run `sql.py`, and is not committed.

## Getting Started

### Prerequisites

- Python 3.10 or higher
- [Ollama](https://ollama.com/) installed and running, with the model pulled:

```bash
ollama pull qwen2.5:0.5b
```

### Installation

```bash
git clone https://github.com/datrisaladi/langgraph-ollama-workflow.git
cd langgraph-ollama-workflow

python -m venv venv
# Windows
.\venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### Configuration

No environment variables are needed. The model name is set in each script (`ChatOllama(model="qwen2.5:0.5b")`); change it there to try another Ollama model.

### Usage

**Support router**, which classifies and routes 6 sample queries:

```bash
python router.py
```

**Persistent chat**: enter a thread ID (press Enter for `user_001`), chat, then type `quit`. Run it again with the same thread ID and the conversation picks up where it left off.

```bash
python sql.py
```

**Student evaluation**, which runs the pipeline for two sample students:

```bash
python student.py
```

## Roadmap

- [ ] Replace the canned department replies in the router with LLM-generated answers
- [ ] Let `student.py` take marks interactively or from a file
- [ ] Add a command for listing and viewing saved threads in `sql.py`
- [ ] Read model names from environment variables

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a pull request

## License

No license has been chosen yet.

## Author

**Datri Saranya Saladi**, B.Tech CSE (AI/ML), VIT-AP

- GitHub: [@datrisaladi](https://github.com/datrisaladi)
- Portfolio: [datri.dev](https://datri.dev)
- LinkedIn: [datri-saranya-saladi](https://www.linkedin.com/in/datri-saranya-saladi/)
