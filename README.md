# Todo App

A command-line todo application that stores tasks in memory with file persistence and rich table display.

## Features

- Add new tasks
- List all tasks with completion status in a rich table format
- Mark tasks as completed
- Remove tasks
- Update task descriptions
- Tasks persist between sessions via JSON file

## Requirements

- Python 3.x
- Optional: `rich` library for enhanced table view (install with `pip install rich`)

## Usage

### Add a new task
```bash
python todo.py add "Your task description here"
```

### List all tasks
```bash
python todo.py list
```

### Mark a task as completed
```bash
python todo.py complete 1  # where 1 is the task number
```

### Remove a task
```bash
python todo.py remove 1  # where 1 is the task number
```

### Update a task
```bash
python todo.py update 1 "New task description"  # where 1 is the task number
```

## Examples

```bash
# Add tasks
python todo.py add "Buy groceries"
python todo.py add "Walk the dog"
python todo.py add "Finish report"

# List all tasks (with rich table if available)
python todo.py list

# Complete the first task
python todo.py complete 1

# Remove the second task
python todo.py remove 2

# Update the third task
python todo.py update 3 "Updated task description"
```

## Enhanced Display

When the `rich` library is installed, the list command displays tasks in a colorful, tabulated format with:
- Task number
- Completion status (green "Completed"/red "Incomplete" text)
- Task description
- Creation timestamp

Without `rich`, a simple text-based table is displayed as fallback.

## Data Persistence

Tasks are automatically saved to `tasks.json` in the same directory. The file is loaded when the application starts and updated after each operation.

## Error Handling

- Invalid commands will show usage information
- Invalid task numbers will show an error message
- Empty task descriptions are rejected