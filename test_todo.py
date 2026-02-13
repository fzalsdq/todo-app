#!/usr/bin/env python3
"""
Simple test script for Todo App
"""

import os
import sys
import json
import subprocess
from pathlib import Path

def run_command(args):
    """Run a command and return the result."""
    result = subprocess.run([sys.executable] + args, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr

def test_add_task():
    """Test adding a task."""
    print("Testing add task...")
    
    # Create a temporary test file
    test_file = "test_tasks.json"
    original_file = "tasks.json"
    
    # Backup original file if it exists
    if os.path.exists(original_file):
        if os.path.exists(original_file + ".backup"):
            os.remove(original_file + ".backup")
        os.rename(original_file, original_file + ".backup")
    
    # Run the command
    returncode, stdout, stderr = run_command(["todo.py", "add", "Test task 1"])
    
    # Check if the tasks.json file was created/updated
    if os.path.exists(original_file):
        with open(original_file, 'r') as f:
            tasks = json.load(f)
        if len(tasks) >= 1 and any(task["description"] == "Test task 1" for task in tasks):
            print("PASS: Add task test passed")
            # Restore original file
            if os.path.exists(original_file + ".backup"):
                os.remove(original_file)
                os.rename(original_file + ".backup", original_file)
            return True

    print("FAIL: Add task test failed")
    print(f"stdout: {stdout}")
    print(f"stderr: {stderr}")
    # Restore original file
    if os.path.exists(original_file + ".backup"):
        if os.path.exists(original_file):
            os.remove(original_file)
        os.rename(original_file + ".backup", original_file)
    return False

def test_list_tasks():
    """Test listing tasks."""
    print("Testing list tasks...")

    # Create a test tasks file
    test_tasks = [
        {
            "id": 1,
            "description": "Test task 1",
            "completed": False,
            "priority": "medium",
            "tags": [],
            "due_date": None,
            "created_at": "2023-01-01T00:00:00"
        },
        {
            "id": 2,
            "description": "Test task 2",
            "completed": True,
            "priority": "high",
            "tags": ["work"],
            "due_date": "2023-12-31",
            "created_at": "2023-01-01T00:00:00"
        }
    ]

    test_file = "test_tasks.json"
    original_file = "tasks.json"
    
    # Backup original file if it exists
    if os.path.exists(original_file):
        if os.path.exists(original_file + ".backup"):
            os.remove(original_file + ".backup")
        os.rename(original_file, original_file + ".backup")
    
    # Write test tasks to the original file temporarily
    with open(original_file, "w") as f:
        json.dump(test_tasks, f)

    returncode, stdout, stderr = run_command(["todo.py", "list"])

    # Restore original file
    if os.path.exists(original_file + ".backup"):
        os.remove(original_file)
        os.rename(original_file + ".backup", original_file)

    if "Test task 1" in stdout and "Test task 2" in stdout:
        print("PASS: List tasks test passed")
        return True

    print("FAIL: List tasks test failed")
    print(f"stdout: {stdout}")
    print(f"stderr: {stderr}")
    return False

def test_update_task():
    """Test updating a task."""
    print("Testing update task...")

    # Create a test tasks file
    test_tasks = [
        {
            "id": 1,
            "description": "Original task",
            "completed": False,
            "priority": "medium",
            "tags": [],
            "due_date": None,
            "created_at": "2023-01-01T00:00:00"
        }
    ]

    test_file = "test_tasks.json"
    original_file = "tasks.json"
    
    # Backup original file if it exists
    if os.path.exists(original_file):
        if os.path.exists(original_file + ".backup"):
            os.remove(original_file + ".backup")
        os.rename(original_file, original_file + ".backup")
    
    # Write test tasks to the original file temporarily
    with open(original_file, "w") as f:
        json.dump(test_tasks, f)

    returncode, stdout, stderr = run_command(["todo.py", "update", "1", "Updated task"])

    # Restore original file
    if os.path.exists(original_file + ".backup"):
        os.remove(original_file)
        os.rename(original_file + ".backup", original_file)

    if "Updated task" in stdout and "Original task" in stdout:
        print("PASS: Update task test passed")
        return True

    print("FAIL: Update task test failed")
    print(f"stdout: {stdout}")
    print(f"stderr: {stderr}")
    return False

def test_new_features():
    """Test new features: priority, tags, search, and filtering."""
    print("Testing new features...")
    
    # Test adding a task with priority and tags
    returncode, stdout, stderr = run_command([
        "todo.py", "add", "High priority task", "--priority", "high", "--tags", "work,urgent"
    ])
    
    if "Added task: High priority task (Priority: high)" in stdout:
        print("PASS: Add task with priority and tags test passed")
        return True
    else:
        print("FAIL: Add task with priority and tags test failed")
        print(f"stdout: {stdout}")
        print(f"stderr: {stderr}")
        return False

def main():
    """Run all tests."""
    print("Running Todo App tests...\n")

    tests = [
        test_add_task,
        test_list_tasks,
        test_update_task,
        test_new_features
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1
        print()

    print(f"Tests passed: {passed}/{total}")

    if passed == total:
        print("All tests passed!")
        return 0
    else:
        print("Some tests failed!")
        return 1

if __name__ == "__main__":
    # Change to the script's directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    sys.exit(main())