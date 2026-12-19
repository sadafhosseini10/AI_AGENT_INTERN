# Predictions

## 1. Virtual Environment

When running outside the virtual environment:
Expected output: False

When running inside the virtual environment:
Expected output: True

## 2. Python Version

Expected output: 3.12.0

## 3. Version Tuple

Input: 3.8.10
Expected output: (3, 8, 10)

## 4. Version Check

Required version: 3.8.10

Expected results:

- True if current Python version is 3.8.10 or newer.
- False if current Python version is older than 3.8.10.

## 5. Full Program Output

Outside the venv (python3 env_check.py):

venv active: False
Python version: 3.12.0
Version check: True

Inside the project (uv run python env_check.py):

venv active: True
Python version: 3.12.0
Version check: True