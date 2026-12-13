# Offline Support Assistant

A small Python command-line application that searches a FAQ and manages support tickets using JSON files.

## Python Version

Python 3.12

## How to Run

Open a terminal in the project folder and run:

``` bash
python3 main.py
```

## Available Commands

- `help <search text>`: Search the FAQ.
- `report`: Create a new support ticket.
- `status <ticket id>`: Display an existing ticket.
- `commands`: Display the available commands.
- `exit`: Close the program.

## Examples

### Example 1: Search the FAQ

``` text
> help cpu

Q: What does the CPU do?
A: The CPU executes program instructions.
```

### Example 2: Create and Check a Ticket

``` text
> report

Ticket title: Internet connection problem
Ticket description: My internet connection is not working.

Ticket created successfully. ID: 4

> status 4

ID: 4
Title: Internet connection problem
Description: My internet connection is not working.
Status: Open
```

## How It Works

1. The user enters a command in the terminal.
2. `main()` identifies the command and calls the appropriate function.
3. Functions such as `search_faq()`, `create_ticket()`, and `get_ticket()` handle the requested operations.
4. The application reads data from or saves data to the JSON files.
5. The result is displayed, and the program waits for the next command.

## Data Storage

- `faq.json`: Stores frequently asked questions, answers, and keywords.
- `tickets.json`: Stores support tickets and their information.

## Limitations

The application is rule-based and uses keyword matching to search the FAQ.

It does not understand natural language and does not use a Large Language Model (LLM), external APIs, or a database.