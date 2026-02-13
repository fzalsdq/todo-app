# Todo App Specification

## Overview
A command-line todo application that allows users to manage their tasks with simple commands.

## Features

### 1. Add Task
- Command: `python todo.py add "task description"`
- Functionality: Adds a new task to the list
- Validation: Task description cannot be empty
- Output: Confirmation message showing the added task

### 2. List Tasks
- Command: `python todo.py list`
- Functionality: Displays all tasks with their completion status
- Output: Numbered list of tasks with checkboxes indicating completion status
- Format: `[✓] Completed task` or `[○] Pending task`

### 3. Complete Task
- Command: `python todo.py complete <task_number>`
- Functionality: Marks a task as completed
- Input: Task number (1-indexed)
- Validation: Task number must exist
- Output: Confirmation message

### 4. Remove Task
- Command: `python todo.py remove <task_number>`
- Functionality: Removes a task from the list
- Input: Task number (1-indexed)
- Validation: Task number must exist
- Output: Confirmation message

## Data Model
Each task has the following properties:
- `id`: Unique identifier (integer)
- `description`: Task description (string)
- `completed`: Completion status (boolean)
- `created_at`: Creation timestamp (ISO format string)

## Persistence
- Tasks stored in memory during runtime
- Tasks saved to `tasks.json` file for persistence between sessions
- File loaded when application starts

## Error Handling
- Invalid commands show usage information
- Invalid task numbers show error message
- Empty task descriptions are rejected

## Technical Requirements
- Written in Python 3.x
- Cross-platform compatibility (Windows, macOS, Linux)
- No external dependencies beyond standard library