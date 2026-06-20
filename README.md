# LangGraph AI Agents & Workflows

A collection of stateful, local AI agent workflows built using **LangGraph**, **LangChain**, and **Ollama** (running Qwen2.5). This repository demonstrates multi-agent routing, rule-based pipelines, and persistent database memory checkpoints.

---

## 🚀 Workflows Included

### 1. 🔍 AI-Powered Customer Support Router (`router.py`)
Uses a local Qwen LLM to classify incoming customer support messages (e.g., billing, technical, general) and dynamically routes them to dedicated specialized nodes using conditional edges.

### 2. 💾 Persistent Chat Memory (`sql.py`)
An interactive CLI chatbot that persists conversation history to a local SQLite database (`memory.db`) using LangGraph's `SqliteSaver`. It supports separate user session threads (e.g., `user_001`, `user_002`), loading your past chats automatically when you re-connect to a thread.

### 3. 🎓 Student Evaluation pipeline (`student.py`)
A state-machine pipeline that takes a student's marks, automatically calculates their grade, generates custom feedback, checks for pass/fail, and maps out the next recommended learning steps.

### 4. 💼 HR Recruitment Screener (`venv/hr.py`)
A multi-node HR recruitment workflow that screens applicant resumes, assigns skills scores, determines if a live interview is needed, and outputs a final hiring recommendation.

---

## 🛠️ Setup & Installation

### Prerequisite: Install Ollama & Pull the Model
1. Install [Ollama](https://ollama.com).
2. Download the lightweight Qwen2.5 model:
   ```bash
   ollama pull qwen2.5:0.5b
