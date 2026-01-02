#!/usr/bin/env python3
"""
Todo data model and business logic module.
Handles todo creation, storage, and operations.
"""

# Global storage for todos (in-memory only)
_todos = {}
_next_id = 1


class Todo:
    """Represents a single todo item."""
    def __init__(self, id, title, description="", status="pending"):
        """Initialize a todo with id, title, description, and status."""
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        if status not in ["pending", "completed"]:
            raise ValueError("Status must be 'pending' or 'completed'")

        self.id = id
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.status = status


def create_todo_storage():
    """Create and return an empty storage container for todos."""
    global _todos, _next_id
    _todos = {}
    _next_id = 1
    return _todos


def get_next_id():
    """Get the next available ID for a new todo."""
    global _next_id
    current_id = _next_id
    _next_id += 1
    return current_id


def list_todos():
    """Return all todos in storage (alias for get_all_todos)."""
    return get_all_todos()


def get_all_todos():
    """Return all todos in storage."""
    return list(_todos.values())


def get_todo_by_id(todo_id):
    """Get a specific todo by its ID."""
    return _todos.get(todo_id)


def create_todo(title, description="", status="pending"):
    """Create a new todo with validation."""
    if not title or not title.strip():
        raise ValueError("Title cannot be empty")

    if status not in ["pending", "completed"]:
        raise ValueError("Status must be 'pending' or 'completed'")

    todo_id = get_next_id()
    todo = Todo(todo_id, title, description, status)
    add_todo(todo)
    return todo


def add_todo(todo):
    """Add a todo to storage."""
    _todos[todo.id] = todo


def update_todo(todo_id, title=None, description=None, status=None):
    """Update a todo's attributes."""
    if todo_id not in _todos:
        return False

    todo = _todos[todo_id]

    if title is not None:
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")
        todo.title = title.strip()

    if description is not None:
        todo.description = description.strip() if description else ""

    if status is not None:
        if status not in ["pending", "completed"]:
            raise ValueError("Status must be 'pending' or 'completed'")
        todo.status = status

    return True


def delete_todo(todo_id):
    """Delete a todo by its ID."""
    if todo_id in _todos:
        del _todos[todo_id]
        return True
    return False