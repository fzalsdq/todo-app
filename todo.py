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
                tasks = json.load(f)
            
            # Migrate old tasks to include new fields
            for task in tasks:
                if 'priority' not in task:
                    task['priority'] = 'medium'
                if 'tags' not in task:
                    task['tags'] = []
                if 'due_date' not in task:
                    task['due_date'] = None
            
            return tasks
        return []

    def save_tasks(self):
        """Save tasks to the storage file."""
        with open(self.storage_file, 'w') as f:
            json.dump(self.tasks, f, indent=2)

    def add_task(self, description, priority="medium", tags=None, due_date=None):
        """Add a new task with priority, tags, and due date."""
        if not description.strip():
            print("Error: Task description cannot be empty.")
            return

        if tags is None:
            tags = []
        
        task = {
            "id": len(self.tasks) + 1 if self.tasks else 1,
            "description": description,
            "completed": False,
            "priority": priority.lower(),
            "tags": tags,
            "due_date": due_date,
            "created_at": datetime.now().isoformat()
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"Added task: {description} (Priority: {priority})")

    def list_tasks(self, filter_status=None, filter_priority=None, filter_tag=None, sort_by=None):
        """List all tasks in a tabulated format with filtering and sorting."""
        # Apply filters
        filtered_tasks = self.tasks
        
        if filter_status is not None:
            filtered_tasks = [task for task in filtered_tasks if task.get('completed', False) == filter_status]
        
        if filter_priority is not None:
            filtered_tasks = [task for task in filtered_tasks if task.get('priority', 'medium') == filter_priority.lower()]
            
        if filter_tag is not None:
            filtered_tasks = [task for task in filtered_tasks if filter_tag.lower() in [tag.lower() for tag in task.get('tags', [])]]
        
        # Apply sorting
        if sort_by == "priority":
            priority_order = {"high": 0, "medium": 1, "low": 2}
            filtered_tasks.sort(key=lambda x: priority_order.get(x.get('priority', 'medium'), 3))
        elif sort_by == "due_date":
            filtered_tasks.sort(key=lambda x: (x.get('due_date') is None, x.get('due_date')))
        elif sort_by == "alphabetical":
            filtered_tasks.sort(key=lambda x: x['description'].lower())
        elif sort_by == "date_created":
            filtered_tasks.sort(key=lambda x: x.get('created_at', ''), reverse=True)
        
        if not filtered_tasks:
            print("No tasks found.")
            return

        if RICH_AVAILABLE:
            # Use rich table for better visualization
            console = Console()
            title = "Todo List"
            if filter_status is not None or filter_priority is not None or filter_tag is not None:
                title += " (Filtered)"
            table = Table(title=title, show_header=True, header_style="bold magenta")
            table.add_column("#", style="dim", width=3)
            table.add_column("Status", style="dim", width=12)
            table.add_column("Priority", style="dim", width=10)
            table.add_column("Tags", min_width=10)
            table.add_column("Description", min_width=20)
            table.add_column("Due Date", justify="right", style="cyan")
            table.add_column("Created At", justify="right", style="green")

            for i, task in enumerate(filtered_tasks, 1):
                status = "[green]Completed[/green]" if task.get('completed', False) else "[red]Incomplete[/red]"
                priority = task.get('priority', 'medium')
                priority_color = {"high": "[red]", "medium": "[yellow]", "low": "[blue]"}
                priority_display = f"{priority_color.get(priority, '[white]')}{priority.title()}[/]"
                tags = task.get('tags', [])
                tags_str = ", ".join(tags) if tags else "None"
                due_date = task.get('due_date')
                due_date_str = due_date if due_date else "None"
                created_at = task.get('created_at', '')
                
                table.add_row(
                    str(i),
                    status,
                    priority_display,
                    tags_str,
                    task['description'],
                    due_date_str,
                    created_at
                )

            console.print(table)
        else:
            # Fallback to simple text display if rich is not available
            title = "\nTodo List"
            if filter_status is not None or filter_priority is not None or filter_tag is not None:
                title += " (Filtered)"
            print(title)
            print("-" * 120)
            for i, task in enumerate(filtered_tasks, 1):
                status = "Completed" if task.get('completed', False) else "Incomplete"
                priority = task.get('priority', 'medium')
                tags = task.get('tags', [])
                due_date = task.get('due_date')
                created_at = task.get('created_at', '')
                print(f"{i:2}. [{status:<9}] {priority:<6} [{', '.join(tags) if tags else 'None':<10}] "
                      f"{task['description']:<30} Due: {due_date or 'None':<12} {created_at}")
            print("-" * 120)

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

    def update_task(self, task_index, new_description=None, new_priority=None, new_tags=None, new_due_date=None):
        """Update a task's description, priority, tags, or due date."""
        if 0 <= task_index < len(self.tasks):
            old_description = self.tasks[task_index]['description']
            
            if new_description is not None:
                self.tasks[task_index]['description'] = new_description
            if new_priority is not None:
                self.tasks[task_index]['priority'] = new_priority.lower()
            if new_tags is not None:
                self.tasks[task_index]['tags'] = new_tags
            if new_due_date is not None:
                self.tasks[task_index]['due_date'] = new_due_date
            
            self.save_tasks()
            print(f"Updated task: '{old_description}'")
        else:
            print("Invalid task number.")

    def search_tasks(self, keyword):
        """Search tasks by keyword in description."""
        keyword_lower = keyword.lower()
        matching_tasks = [task for task in self.tasks if keyword_lower in task['description'].lower()]
        
        if not matching_tasks:
            print(f"No tasks found containing '{keyword}'.")
            return

        if RICH_AVAILABLE:
            # Use rich table for better visualization
            console = Console()
            table = Table(title=f"Search Results for '{keyword}'", show_header=True, header_style="bold magenta")
            table.add_column("#", style="dim", width=3)
            table.add_column("Status", style="dim", width=12)
            table.add_column("Priority", style="dim", width=10)
            table.add_column("Tags", min_width=10)
            table.add_column("Description", min_width=20)
            table.add_column("Due Date", justify="right", style="cyan")
            table.add_column("Created At", justify="right", style="green")

            for i, task in enumerate(matching_tasks, 1):
                status = "[green]Completed[/green]" if task.get('completed', False) else "[red]Incomplete[/red]"
                priority_color = {"high": "[red]", "medium": "[yellow]", "low": "[blue]"}
                priority = task.get('priority', 'medium')
                priority_display = f"{priority_color.get(priority, '[white]')}{priority.title()}[/]"
                tags = task.get('tags', [])
                tags_str = ", ".join(tags) if tags else "None"
                due_date = task.get('due_date')
                due_date_str = due_date if due_date else "None"
                
                table.add_row(
                    str(i),
                    status,
                    priority_display,
                    tags_str,
                    task['description'],
                    due_date_str,
                    task.get('created_at', '')
                )

            console.print(table)
        else:
            # Fallback to simple text display if rich is not available
            print(f"\nSearch Results for '{keyword}':")
            print("-" * 120)
            for i, task in enumerate(matching_tasks, 1):
                status = "Completed" if task.get('completed', False) else "Incomplete"
                priority = task.get('priority', 'medium')
                tags = task.get('tags', [])
                due_date = task.get('due_date')
                print(f"{i:2}. [{status:<9}] {priority:<6} [{', '.join(tags) if tags else 'None':<10}] "
                      f"{task['description']:<30} Due: {due_date or 'None':<12} {task.get('created_at', '')}")
            print("-" * 120)


def main():
    if len(sys.argv) < 2:
        print("Usage: python todo.py [add|list|complete|remove|update|search] [args]")
        print("Examples:")
        print("  python todo.py add \"Buy groceries\"")
        print("  python todo.py add \"Buy groceries\" --priority high --tags home,shopping")
        print("  python todo.py list")
        print("  python todo.py list --filter-status incomplete")
        print("  python todo.py list --filter-priority high")
        print("  python todo.py list --filter-tag work")
        print("  python todo.py list --sort priority")
        print("  python todo.py complete 1")
        print("  python todo.py remove 1")
        print("  python todo.py update 1 \"Buy groceries and cook dinner\" --priority medium --tags shopping,cooking")
        print("  python todo.py search \"groceries\"")
        print("\nNote: Install 'rich' library for enhanced table view: pip install rich")
        sys.exit(1)

    app = TodoApp()

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Please provide a task description.")
            sys.exit(1)
        
        # Parse arguments
        description_parts = []
        priority = "medium"
        tags = []
        due_date = None
        i = 2
        while i < len(sys.argv):
            if sys.argv[i] == "--priority" and i + 1 < len(sys.argv):
                priority = sys.argv[i + 1]
                i += 2
            elif sys.argv[i] == "--tags" and i + 1 < len(sys.argv):
                tags = [tag.strip() for tag in sys.argv[i + 1].split(',')]
                i += 2
            elif sys.argv[i] == "--due" and i + 1 < len(sys.argv):
                due_date = sys.argv[i + 1]
                i += 2
            else:
                description_parts.append(sys.argv[i])
                i += 1
        
        description = " ".join(description_parts)
        app.add_task(description, priority=priority, tags=tags, due_date=due_date)

    elif command == "list":
        # Parse arguments for filtering and sorting
        filter_status = None
        filter_priority = None
        filter_tag = None
        sort_by = None
        
        i = 2
        while i < len(sys.argv):
            if sys.argv[i] == "--filter-status" and i + 1 < len(sys.argv):
                filter_status = sys.argv[i + 1].lower() == "completed"
                i += 2
            elif sys.argv[i] == "--filter-priority" and i + 1 < len(sys.argv):
                filter_priority = sys.argv[i + 1]
                i += 2
            elif sys.argv[i] == "--filter-tag" and i + 1 < len(sys.argv):
                filter_tag = sys.argv[i + 1]
                i += 2
            elif sys.argv[i] == "--sort" and i + 1 < len(sys.argv):
                sort_by = sys.argv[i + 1]
                i += 2
            else:
                print(f"Unknown argument: {sys.argv[i]}")
                sys.exit(1)
        
        app.list_tasks(filter_status=filter_status, filter_priority=filter_priority, 
                      filter_tag=filter_tag, sort_by=sort_by)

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
            
            # Parse arguments
            new_description = None
            new_priority = None
            new_tags = None
            new_due_date = None
            
            description_parts = []
            i = 3
            while i < len(sys.argv):
                if sys.argv[i] == "--priority" and i + 1 < len(sys.argv):
                    new_priority = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--tags" and i + 1 < len(sys.argv):
                    new_tags = [tag.strip() for tag in sys.argv[i + 1].split(',')]
                    i += 2
                elif sys.argv[i] == "--due" and i + 1 < len(sys.argv):
                    new_due_date = sys.argv[i + 1]
                    i += 2
                else:
                    description_parts.append(sys.argv[i])
                    i += 1
            
            if description_parts:
                new_description = " ".join(description_parts)
            
            app.update_task(task_num, new_description=new_description, 
                           new_priority=new_priority, new_tags=new_tags, 
                           new_due_date=new_due_date)
        except ValueError:
            print("Please provide a valid task number.")

    elif command == "search":
        if len(sys.argv) < 3:
            print("Please provide a search keyword.")
            sys.exit(1)
        keyword = " ".join(sys.argv[2:])
        app.search_tasks(keyword)

    else:
        print(f"Unknown command: {command}")
        print("Available commands: add, list, complete, remove, update, search")
        sys.exit(1)


if __name__ == "__main__":
    main()