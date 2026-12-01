CLI Task Tracker

A lightweight Python command-line to-do list application split into a data/persistence module (tasks_model.py) and a CLI entry point (todo.py), persisting tasks locally in tasks.json.

Features

Modular Architecture: Separates the Task dataclass and TodoManager persistence/business logic (tasks_model.py) from CLI argument parsing (todo.py).

Persistent Storage: Loads and saves task state in tasks.json via TodoManager, recovering gracefully from missing files or corrupted JSON (FileNotFoundError, json.JSONDecodeError).

Dynamic ID Assignment: Computes the next task ID with max(task.id for task in self.tasks) + 1 (defaulting to 1 when empty) so IDs remain unique after deletions.

Validation & Error Handling: Strips whitespace and rejects empty/blank task titles in Task.__post_init__ (ValueError), catches non-integer IDs on Complete and Delete (ValueError), and checks len(sys.argv) before indexing arguments.

Task Management Commands:

List: Display all saved tasks.

Add: Add a new task with a required title and optional description (done defaults to false).

Complete: Mark a task as completed by ID.

Delete: Remove a task by ID.

Project Structure

tasks_model.py: Defines the Task dataclass (with validation in __post_init__) and TodoManager (load_tasks, save_tasks, add_task, complete_task, delete_task).

todo.py: Parses CLI arguments from sys.argv, dispatches commands to TodoManager, and prints user-facing output or validation messages.

tasks.json: Local JSON store created/updated automatically when tasks are modified.

Data Model

Tasks are stored in tasks.json as a list of objects matching the Task fields:

[
  {
    "id": 1,
    "title": "Buy milk",
    "description": "2L carton",
    "done": false
  }
]


Prerequisites

Python 3.x

Usage

Run commands from your project directory with your virtual environment activated:

List Tasks

python todo.py List


Add a Task

python todo.py Add "Buy milk" "2L carton"


Mark a Task as Complete

python todo.py Complete 1


Delete a Task

python todo.py Delete 1


How It Works

Data Model (Task): Uses @dataclass with id: int, title: str, description: str, and done: bool = False, trimming strings and raising ValueError if title is empty after stripping in __post_init__.

Persistence (TodoManager): Reads tasks.json using with open(..., "r", encoding="utf-8") and json.load(), hydrating Task instances, and writes back with json.dump() via with open(..., "w", encoding="utf-8").

CLI Routing (todo.py): Validates sys.argv length, converts task IDs to int inside try / except ValueError, and catches ValueError from add_task() to print clean error messages instead of tracebacks.