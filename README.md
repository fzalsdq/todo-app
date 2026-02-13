# Todo App

A command-line todo application that stores tasks in memory with file persistence and rich table display. Enhanced with priority levels, tags, search, and sorting capabilities.

## Features

- Add new tasks with priority levels and tags
- List all tasks with completion status in a rich table format
- Mark tasks as completed
- Remove tasks
- Update task descriptions, priorities, tags, and due dates
- Search tasks by keyword
- Filter tasks by status, priority, or tags
- Sort tasks by priority, due date, alphabetical order, or creation date
- Tasks persist between sessions via JSON file

## Requirements

- Python 3.x
- Optional: `rich` library for enhanced table view (install with `pip install rich`)

## Usage

### Add a new task
```bash
python todo.py add "Your task description here"
```

### Add a task with priority and tags
```bash
python todo.py add "High priority task" --priority high --tags work,urgent
```

### Add a task with due date
```bash
python todo.py add "Submit report" --priority high --due 2023-12-31
```

### List all tasks
```bash
python todo.py list
```

### List tasks with filters
```bash
python todo.py list --filter-status incomplete      # Show only incomplete tasks
python todo.py list --filter-priority high         # Show only high priority tasks
python todo.py list --filter-tag work              # Show only tasks tagged with 'work'
```

### List tasks with sorting
```bash
python todo.py list --sort priority                # Sort by priority (high to low)
python todo.py list --sort due_date                # Sort by due date
python todo.py list --sort alphabetical            # Sort alphabetically
python todo.py list --sort date_created            # Sort by creation date (newest first)
```

### Search tasks
```bash
python todo.py search "groceries"                  # Find tasks containing 'groceries'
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
python todo.py update 1 "Updated task" --priority high --tags important
```

## Examples

```bash
# Add tasks with priorities and tags
python todo.py add "Buy groceries" --priority medium --tags shopping,home
python todo.py add "Prepare presentation" --priority high --tags work,important --due 2023-12-15
python todo.py add "Call dentist" --priority low --tags personal

# List all tasks (with rich table if available)
python todo.py list

# List only high priority tasks
python todo.py list --filter-priority high

# List tasks sorted by priority
python todo.py list --sort priority

# Search for tasks containing 'presentation'
python todo.py search "presentation"

# Complete the first task
python todo.py complete 1

# Remove the second task
python todo.py remove 2

# Update the third task with new priority and tags
python todo.py update 3 "Updated task description" --priority high --tags urgent,work
```

## Enhanced Display

When the `rich` library is installed, the list command displays tasks in a colorful, tabulated format with:
- Task number
- Completion status (green "Completed"/red "Incomplete" text)
- Priority level (red for high, yellow for medium, blue for low)
- Tags associated with the task
- Task description
- Due date (if set)
- Creation timestamp

Without `rich`, a simple text-based table is displayed as fallback with similar information.

## Data Persistence

Tasks are automatically saved to `tasks.json` in the same directory. The file is loaded when the application starts and updated after each operation. Each task now includes:
- `id`: Unique identifier (integer)
- `description`: Task description (string)
- `completed`: Completion status (boolean)
- `priority`: Priority level (string: high, medium, low)
- `tags`: List of tags (array of strings)
- `due_date`: Due date (string or null)
- `created_at`: Creation timestamp (ISO format string)

## Error Handling

- Invalid commands will show usage information
- Invalid task numbers will show an error message
- Empty task descriptions are rejected
- Invalid priority levels will default to 'medium'