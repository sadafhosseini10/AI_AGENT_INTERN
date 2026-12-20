# weather-card

A small Python project built with `uv`. It prints an English business card inside an aligned frame using f-strings (`card.py`), and a colored panel using the `rich` library (`panel_demo.py`). The REPL experiments are written in `repl_log.md`.

## How to run

```bash
uv sync
uv run card.py
uv run panel_demo.py
```

## Project files (نقش فایل‌ها)

| File / Folder      | Role |
|--------------------|------|
| `pyproject.toml`   | Project settings: name, version, required Python version and dependencies such as `rich`. |
| `uv.lock`          | Exact locked versions of all dependencies, so everyone gets the same environment. |
| `.python-version`  | The Python version of this project; `uv` reads it automatically. |
| `.venv`            | The project's virtual environment where the packages are installed. It is not committed to Git. |

## Recreate .venv (زمان بازسازی .venv)

When to recreate `.venv`: after cloning the project on a new machine, when `.venv` is deleted or broken, or after `pyproject.toml` or `uv.lock` change.

زمان بازسازی `.venv`: بعد از clone کردن پروژه روی سیستم جدید، وقتی `.venv` پاک یا خراب شده، یا بعد از تغییر `pyproject.toml` و `uv.lock`.

Command to rebuild `.venv`:

```bash
uv sync
```

## VS Code Interpreter

The VS Code Python Interpreter is set to this project's `.venv`. Press `Ctrl+Shift+P`, choose **Python: Select Interpreter**, then pick `.venv/bin/python` (on WSL/Linux) or `.venv\Scripts\python.exe` (on Windows).