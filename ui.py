#!/usr/bin/env python3
"""
Console UI module for the Todo Application.
Handles all user input and output operations.
"""

from todo import create_todo, list_todos, get_todo_by_id, update_todo, delete_todo


def display_main_menu():
    """Display the main menu options to the user."""
    print("\n" + "="*40)
    print("TODO APPLICATION - MAIN MENU")
    print("="*40)
    print("1. Create a new todo")
    print("2. List all todos")
    print("3. View a single todo")
    print("4. Update a todo")
    print("5. Delete a todo")
    print("6. Exit")
    print("="*40)


def clear_screen():
    """Clear screen or add separator for better UX."""
    print("\n" + "-"*50 + "\n")


def format_todo_display(todo):
    """Format a single todo for consistent display."""
    desc = todo.description if todo.description else "(no description)"
    return f"ID: {todo.id} | Title: {todo.title} | Description: {desc} | Status: {todo.status}"


def get_user_choice():
    """Get and validate user menu selection."""
    try:
        choice = input("Please select an option (1-6): ").strip()
        if choice in ["1", "2", "3", "4", "5", "6"]:
            return choice
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
            return None
    except KeyboardInterrupt:
        print("\nExiting application...")
        return "6"


def create_todo_ui():
    """UI function for creating a new todo."""
    print("\n--- Create New Todo ---")
    title = input("Enter title: ").strip()

    if not title:
        print("Error: Title cannot be empty.")
        return False

    description = input("Enter description (optional, press Enter to skip): ").strip()
    status_input = input("Enter status (pending/completed, default: pending): ").strip().lower()

    if not status_input:
        status_input = "pending"
    elif status_input not in ["pending", "completed"]:
        print("Invalid status. Using 'pending'.")
        status_input = "pending"

    try:
        todo = create_todo(title, description, status_input)
        print(f"Todo created successfully with ID: {todo.id}")
        return True
    except ValueError as e:
        print(f"Error creating todo: {e}")
        return False


def list_todos_ui():
    """UI function for listing all todos."""
    print("\n--- All Todos ---")
    todos = list_todos()

    if not todos:
        print("No todos found.")
        return

    print(f"{'ID':<4} {'Title':<20} {'Description':<30} {'Status':<10}")
    print("-" * 70)
    for todo in todos:
        desc = todo.description if todo.description else "(no description)"
        print(f"{todo.id:<4} {todo.title[:19]:<20} {desc[:29]:<30} {todo.status:<10}")


def view_todo_ui():
    """UI function for viewing a single todo."""
    print("\n--- View Todo ---")
    try:
        todo_id = int(input("Enter todo ID: "))
        todo = get_todo_by_id(todo_id)

        if todo:
            print(f"\nID: {todo.id}")
            print(f"Title: {todo.title}")
            print(f"Description: {todo.description if todo.description else '(no description)'}")
            print(f"Status: {todo.status}")
        else:
            print(f"Todo with ID {todo_id} not found.")
    except ValueError:
        print("Invalid ID. Please enter a number.")


def update_todo_ui():
    """UI function for updating a todo."""
    print("\n--- Update Todo ---")
    try:
        todo_id = int(input("Enter todo ID to update: "))
        todo = get_todo_by_id(todo_id)

        if not todo:
            print(f"Todo with ID {todo_id} not found.")
            return False

        print(f"Current todo: {todo.title} - {todo.status}")

        new_title = input(f"Enter new title (current: '{todo.title}', press Enter to keep current): ").strip()
        new_description = input(f"Enter new description (current: '{todo.description}', press Enter to keep current): ").strip()
        new_status = input(f"Enter new status (current: '{todo.status}', pending/completed, press Enter to keep current): ").strip().lower()

        # Use current values if no new input
        if not new_title:
            new_title = None
        else:
            new_title = new_title

        if not new_description:
            new_description = None
        else:
            new_description = new_description

        if not new_status:
            new_status = None
        elif new_status not in ["pending", "completed"]:
            print("Invalid status. Keeping current status.")
            new_status = None

        try:
            success = update_todo(todo_id, new_title, new_description, new_status)
            if success:
                print("Todo updated successfully.")
                return True
            else:
                print("Error updating todo.")
                return False
        except ValueError as e:
            print(f"Error updating todo: {e}")
            return False
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return False


def delete_todo_ui():
    """UI function for deleting a todo."""
    print("\n--- Delete Todo ---")
    try:
        todo_id = int(input("Enter todo ID to delete: "))
        success = delete_todo(todo_id)

        if success:
            print(f"Todo with ID {todo_id} deleted successfully.")
            return True
        else:
            print(f"Todo with ID {todo_id} not found.")
            return False
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return False