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
    # Clean up any existing test file
    if os.path.exists("test_tasks.json"):
        os.remove("test_tasks.json")
        
    # Temporarily rename the main file for testing
    if os.path.exists("tasks.json"):
        os.rename("tasks.json", "tasks.json.backup")
    
    returncode, stdout, stderr = run_command(["todo.py", "add", "Test task 1"])
    
    # Rename back
    if os.path.exists("tasks.json.backup"):
        os.rename("tasks.json.backup", "tasks.json")
    
    # Check if the temporary file was created
    if os.path.exists("test_tasks.json"):
        with open("test_tasks.json", 'r') as f:
            tasks = json.load(f)
        if len(tasks) == 1 and tasks[0]["description"] == "Test task 1":
            print("✓ Add task test passed")
            os.remove("test_tasks.json")
            return True
    
    print("✗ Add task test failed")
    print(f"stdout: {stdout}")
    print(f"stderr: {stderr}")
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
            "created_at": "2023-01-01T00:00:00"
        },
        {
            "id": 2,
            "description": "Test task 2",
            "completed": True,
            "created_at": "2023-01-01T00:00:00"
        }
    ]
    
    with open("test_tasks.json", "w") as f:
        json.dump(test_tasks, f)
    
    returncode, stdout, stderr = run_command(["todo.py", "list"])
    
    # Restore original file if it exists
    if os.path.exists("tasks.json"):
        os.rename("tasks.json", "tasks_backup.json")
        os.rename("test_tasks.json", "tasks.json")
    else:
        os.rename("test_tasks.json", "tasks.json")
    
    if "Test task 1" in stdout and "Test task 2" in stdout:
        print("✓ List tasks test passed")
        return True
    
    print("✗ List tasks test failed")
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
            "created_at": "2023-01-01T00:00:00"
        }
    ]
    
    with open("test_tasks.json", "w") as f:
        json.dump(test_tasks, f)
    
    returncode, stdout, stderr = run_command(["todo.py", "update", "1", "Updated task"])
    
    # Restore original file if it exists
    if os.path.exists("tasks.json"):
        os.rename("tasks.json", "tasks_backup.json")
        os.rename("test_tasks.json", "tasks.json")
    else:
        os.rename("test_tasks.json", "tasks.json")
    
    if "Updated task" in stdout and "Original task" in stdout:
        print("✓ Update task test passed")
        return True
    
    print("✗ Update task test failed")
    print(f"stdout: {stdout}")
    print(f"stderr: {stderr}")
    return False

def main():
    """Run all tests."""
    print("Running Todo App tests...\n")
    
    tests = [
        test_add_task,
        test_list_tasks,
        test_update_task
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("All tests passed! ✓")
        return 0
    else:
        print("Some tests failed! ✗")
        return 1

if __name__ == "__main__":
    # Change to the script's directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    sys.exit(main())