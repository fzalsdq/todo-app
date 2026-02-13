#!/usr/bin/env python3
"""
Todo CLI Application

A command-line todo application that stores tasks in memory.
"""

import json
import os
import sys
from datetime import datetime

# Import rich for tabulated view
try:
    from rich.console import Console
    from rich.table import Table
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False


class TodoApp:
    def __init__(self, storage_file="tasks.json"):
        self.storage_file = storage_file
        self.tasks = self.load_tasks()

    def load_tasks(self):
        """Load tasks from the storage file."""
        if os.path.exists(self.storage_file):
            with open(self.storage_file, 'r') as f:
                return json.load(f)
        return []

    def save_tasks(self):
        """Save tasks to the storage file."""
        with open(self.storage_file, 'w') as f:
            json.dump(self.tasks, f, indent=2)

    def add_task(self, description):
        """Add a new task."""
        if not description.strip():
            print("Error: Task description cannot be empty.")
            return
            
        task = {
            "id": len(self.tasks) + 1 if self.tasks else 1,
            "description": description,
            "completed": False,
            "created_at": datetime.now().isoformat()
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"Added task: {description}")

    def list_tasks(self):
        """List all tasks in a tabulated format."""
        if not self.tasks:
            print("No tasks found.")
            return

        if RICH_AVAILABLE:
            # Use rich table for better visualization
            console = Console()
            table = Table(title="Todo List", show_header=True, header_style="bold magenta")
            table.add_column("#", style="dim", width=3)
            table.add_column("Status", style="dim", width=12)
            table.add_column("Description", min_width=20)
            table.add_column("Created At", justify="right", style="green")

            for i, task in enumerate(self.tasks, 1):
                status = "[green]Completed[/green]" if task['completed'] else "[red]Incomplete[/red]"
                table.add_row(
                    str(i),
                    status,
                    task['description'],
                    task['created_at']
                )

            console.print(table)
        else:
            # Fallback to simple text display if rich is not available
            print("\nTodo List:")
            print("-" * 80)
            for i, task in enumerate(self.tasks, 1):
                status = "Completed" if task['completed'] else "Incomplete"
                print(f"{i:2}. [{status:<9}] {task['description']:<40} {task['created_at']}")
            print("-" * 80)

    def complete_task(self, task_index):
        """Mark a task as completed."""
        if 0 <= task_index < len(self.tasks):
            self.tasks[task_index]['completed'] = True
            self.save_tasks()
            print(f"Completed task: {self.tasks[task_index]['description']}")
        else:
            print("Invalid task number.")

    def remove_task(self, task_index):
        """Remove a task."""
        if 0 <= task_index < len(self.tasks):
            removed_task = self.tasks.pop(task_index)
            self.save_tasks()
            print(f"Removed task: {removed_task['description']}")
        else:
            print("Invalid task number.")
            
    def update_task(self, task_index, new_description):
        """Update a task's description."""
        if 0 <= task_index < len(self.tasks):
            old_description = self.tasks[task_index]['description']
            self.tasks[task_index]['description'] = new_description
            self.save_tasks()
            print(f"Updated task: '{old_description}' -> '{new_description}'")
        else:
            print("Invalid task number.")


def main():
    if len(sys.argv) < 2:
        print("Usage: python todo.py [add|list|complete|remove|update] [args]")
        print("Examples:")
        print("  python todo.py add \"Buy groceries\"")
        print("  python todo.py list")
        print("  python todo.py complete 1")
        print("  python todo.py remove 1")
        print("  python todo.py update 1 \"Buy groceries and cook dinner\"")
        print("\nNote: Install 'rich' library for enhanced table view: pip install rich")
        sys.exit(1)

    app = TodoApp()

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Please provide a task description.")
            sys.exit(1)
        description = " ".join(sys.argv[2:])
        app.add_task(description)
    
    elif command == "list":
        app.list_tasks()
    
    elif command == "complete":
        if len(sys.argv) < 3:
            print("Please provide a task number.")
            sys.exit(1)
        try:
            task_num = int(sys.argv[2]) - 1
            app.complete_task(task_num)
        except ValueError:
            print("Please provide a valid task number.")
    
    elif command == "remove":
        if len(sys.argv) < 3:
            print("Please provide a task number.")
            sys.exit(1)
        try:
            task_num = int(sys.argv[2]) - 1
            app.remove_task(task_num)
        except ValueError:
            print("Please provide a valid task number.")
    
    elif command == "update":
        if len(sys.argv) < 4:
            print("Please provide a task number and new description.")
            sys.exit(1)
        try:
            task_num = int(sys.argv[2]) - 1
            new_description = " ".join(sys.argv[3:])
            app.update_task(task_num, new_description)
        except ValueError:
            print("Please provide a valid task number.")
    
    else:
        print(f"Unknown command: {command}")
        print("Available commands: add, list, complete, remove, update")
        sys.exit(1)


if __name__ == "__main__":
    main()