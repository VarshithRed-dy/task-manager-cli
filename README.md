# Task Manager CLI App

A command-line task management application built using Python and SQLite.

This app allows users to add, view, edit, complete, delete, and filter tasks. Tasks are stored persistently in a local SQLite database.

## Features

- Add tasks with a title, priority, and optional due date
- List all saved tasks
- Filter tasks by status or priority
- Mark tasks as completed
- Edit existing tasks
- Delete tasks with confirmation
- Store tasks persistently using SQLite
- Validate user input such as priority and due date
- Display tasks in a clean terminal table

## Tech Used

- Python
- SQLite
- argparse
- sqlite3
- datetime

## Project Structure

```text
task_manager/
├── main.py       # CLI argument parsing and command routing
├── db.py         # Database connection and table creation
├── tasks.py      # Task CRUD operations and validation
├── display.py    # Terminal output formatting
├── tasks.db      # Auto-created SQLite database file
└── README.md     # Project documentation
```

## How to Run

Clone the repository and move into the project folder:

```bash
git clone https://github.com/VarshithRed-dy/task-manager-cli.git
cd task_manager
```

Run the app:

```bash
python3 main.py
```

Show help:

```bash
python3 main.py --help
```

## Commands

### Add a task

```bash
python3 main.py add "Study Python" --priority high --due 2026-06-01
```

### Add a task without a due date

```bash
python3 main.py add "Clean desk"
```

### List all tasks

```bash
python3 main.py list
```

### Filter by priority

```bash
python3 main.py list --priority high
```

### Filter by status

```bash
python3 main.py list --status pending
```

### Mark a task as completed

```bash
python3 main.py complete 1
```

### Edit a task

```bash
python3 main.py edit 1 --title "Study SQLite" --priority medium --due 2026-06-05
```

### Delete a task

```bash
python3 main.py delete 1
```

## What I Learned

While building this project, I learned how to:

- Structure a Python project using separate files for separate responsibilities
- Use SQLite for persistent local storage
- Write SQL queries for CRUD operations
- Use parameterized queries to safely pass values into SQL
- Parse command-line arguments using argparse
- Validate user input
- Handle database errors gracefully
- Format terminal output cleanly

## Future Improvements

Possible future improvements include:

- Add sorting by due date or priority
- Add search by keyword
- Add overdue task detection
- Add unit tests
- Export tasks to CSV
