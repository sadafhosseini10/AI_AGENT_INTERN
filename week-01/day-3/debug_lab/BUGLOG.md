# BUGLOG

## Bug 1: Virtual environment detection

Input: prefix="/project/.venv", base_prefix="/usr"
Before fix: prefix == base_prefix returned False (wrong)
After fix: prefix != base_prefix returns True (correct)

## Bug 2: Version conversion

Input: "3.10.0" and "3.9.0"
Before fix: as strings, "3.10.0" > "3.9.0" gave False (wrong)
After fix: (3, 10, 0) > (3, 9, 0) gives True (correct)

## Bug 3: Version comparison

Input: current "3.12.0", required "3.8.10"
Before fix: string comparison gave False (wrong)
After fix: tuple comparison gives True (correct)

## Bug 4: Python version retrieval

Input: sys.version = "3.12.0 (main, ...) [GCC ...]"
Before fix: the whole string was used, so conversion to int crashed
After fix: sys.version.split()[0] gives "3.12.0"

## Lesson

### Script vs REPL

A Script is a .py file that runs from start to end as one program.
REPL is interactive: you type one command, Python runs it
and prints the result right away.