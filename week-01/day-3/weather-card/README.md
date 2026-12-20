# weather-card

A small Python project built with uv. It prints an English business card inside an aligned frame using f-strings (card.py), and a colored panel using the rich library (panel_demo.py). The REPL experiments are written in repl_log.md.

## How to run

    uv sync
    uv run card.py
    uv run panel_demo.py

## نقش فایل‌ها (Project files)

| File / Folder    | Role |
|------------------|------|
| pyproject.toml   | Project settings: name, version, required Python version and dependencies such as rich. |
| uv.lock          | Exact locked versions of all dependencies, so everyone gets the same environment. |
| .python-version  | The Python version of this project; uv reads it automatically. |
| .venv            | The project's virtual environment where the packages are installed. It is not committed to Git. |

## زمان بازسازی .venv (When to recreate .venv)

زمان بازسازی .venv: هر وقت پوشه .venv پاک یا خراب شد، یا پروژه را روی سیستم جدید clone کردی، یا فایل pyproject.toml و uv.lock تغییر کرد.

When to recreate .venv: when it is deleted or broken, after cloning the project on a new machine, or after pyproject.toml and uv.lock change.

دستور بازسازی (command to recreate .venv):

    uv sync

## VS Code Interpreter

The VS Code Python Interpreter is set to this project's .venv. Press Ctrl+Shift+P, choose Python: Select Interpreter, then pick .venv/bin/python (on WSL/Linux) or .venv\Scripts\python.exe (on Windows).