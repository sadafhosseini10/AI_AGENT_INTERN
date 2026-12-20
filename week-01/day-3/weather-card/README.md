# weather-card

A small Python project that prints an English business card inside an aligned
frame using f-strings, and a colored panel using `rich`. Built with `uv`.

## How to run

```bash
uv sync
uv run card.py
uv run panel_demo.py
```

## Project files

| File / Folder      | What it does |
|--------------------|--------------|
| `pyproject.toml`   | Project settings: name, version, Python version and dependencies (e.g. `rich`). |
| `uv.lock`          | Exact locked versions of all dependencies so everyone gets the same environment. |
| `.python-version`  | The Python version this project uses; `uv` reads it automatically. |
| `.venv`            | The project's virtual environment where the packages are installed. It is not committed to Git. |

## Recreate `.venv`

If `.venv` is deleted or broken, run in the project folder:

```bash
uv sync
```

## VS Code Interpreter

Press `Ctrl+Shift+P`, choose **Python: Select Interpreter**, then pick the
interpreter inside this project's `.venv` (`.venv\bin\python` on WSL/Linuux).