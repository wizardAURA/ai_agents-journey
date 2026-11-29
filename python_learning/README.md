# CLI Task Tracker (Script 2)

A lightweight Python command-line to-do list application that persists task state locally in a JSON file (`tasks.json`).

## Features

- **Persistent Storage:** Automatically creates, loads, and saves state to `tasks.json`.
- **Dynamic ID Assignment:** Generates the next task ID using `max() + 1` so IDs stay unique after deletions.
- **Safe Command Routing:** Parses command-line arguments with `sys.argv` and handles missing files, invalid JSON, and non-numeric IDs (`FileNotFoundError`, `JSONDecodeError`, `ValueError`).
- **Task Management Commands:**
  - `List`: Display all saved tasks.
  - `Add`: Add a new task with a title and `"done": false`.
  - `Done`: Mark a task as completed by ID.
  - `Delete`: Remove a task by ID.

## Data Model

Tasks are stored in `tasks.json` as a list of objects (dictionaries in Python):

```json
[
  {
    "id": 1,
    "title": "Complete Python project",
    "done": false
  }
]
```

## Prerequisites

- Python 3.x

## Usage

Run commands from your project directory with your virtual environment activated:

### List Tasks

```bash
python todo.py List
```

### Add a Task

```bash
python todo.py Add "Buy milk"
```

### Mark a Task as Done

```bash
python todo.py Done 1
```

### Delete a Task

```bash
python todo.py Delete 1
```

## How It Works

- **File I/O:** Uses `with open(..., encoding="utf-8")` context managers to safely read and write `tasks.json`.
- **JSON Persistence:** Uses `json.load()` to read tasks into memory and `json.dump(..., indent=2)` to write formatted JSON back to disk.
- **Input Validation:** Checks `len(sys.argv)` before reading positional arguments, strips empty task titles on `Add`, and converts ID arguments to `int` before matching `task["id"]`.