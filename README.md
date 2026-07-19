# To-Do List App

A simple command-line To-Do List application built in Python. Final mini project for a 5-Day Python Bootcamp — combines concepts from Days 1-4 (control flow, data structures, OOP, exception handling, and JSON file persistence).

## Features

- Add tasks with a title, priority (low/medium/high), and optional due date
- View all tasks
- View tasks sorted by priority (high → low)
- Mark tasks as done
- Delete tasks
- Data is saved automatically to `tasks.json`, so tasks persist between runs
- Handles invalid input gracefully (bad priority, bad date format, invalid menu choice) without crashing

## How to Run

1. Make sure Python 3.11+ is installed.
2. Open a terminal in this folder.
3. Run the app:
   ```
   python todo.py
   ```
4. Follow the on-screen menu (options 1-6).

## How to Run Tests

```
python test_todo.py
```
This runs 3 assert-based checks confirming that adding tasks, error handling, and marking/deleting tasks all work correctly. If everything passes, you'll see `All tests passed!`.

## Project Structure

```
todo_project/
├── todo.py          # Main application (Task class, TodoList class, CLI menu)
├── test_todo.py      # Assert-based tests
├── tasks.json         # Auto-created when you add your first task (stores saved tasks)
└── README.md
```

## Concepts Used

- **Day 1:** loops, conditionals, input validation
- **Day 2:** lists, dictionaries (used internally for JSON conversion)
- **Day 3:** OOP — `Task` and `TodoList` classes, `__init__`, `self`, methods
- **Day 4:** custom exceptions (`InvalidPriorityError`, `InvalidDateError`, `TaskNotFoundError`), JSON file read/write, `try/except`
- **Day 5:** Git version control, assert-based testing
