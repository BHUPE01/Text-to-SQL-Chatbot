# Text-to-SQL Chatbot

## Overview
A schema-aware Text-to-SQL chatbot that converts natural language questions into SQL queries, executes them safely against a SQLite database, and displays results via a web UI.

This project demonstrates full-stack development, prompt engineering, SQL validation, and safe database interaction with LLM integration.

---

## Features
- **Schema-aware SQL generation:** Automatically extracts table and column metadata and injects into prompts.
- **LLM-driven:** Uses OpenAI API to generate SQL queries from natural language.
- **SQL safety layer:** Blocks all destructive queries (INSERT, UPDATE, DELETE, DROP, ALTER, CREATE).
- **Web UI:** Built with Streamlit for interactive question input and result display.
- **Logging:** Tracks executed queries, blocked queries, and errors.
- **Docker-ready:** Runs in containerized environment for easy deployment.

---

## Demo
1. Clone the repo
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
