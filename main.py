#!/usr/bin/env python3
"""
Main entry point for the Todo Application.
This file controls the application flow and integrates UI and business logic.
"""

from ui import display_main_menu, get_user_choice, create_todo_ui, list_todos_ui, view_todo_ui, update_todo_ui, delete_todo_ui
from todo import create_todo_storage


def main():
    """Main application entry point."""
    print("Todo Application - Starting...")

    # Initialize the todo storage
    create_todo_storage()

    # Main application loop
    while True:
        display_main_menu()
        choice = get_user_choice()

        if choice == "1":
            create_todo_ui()
        elif choice == "2":
            list_todos_ui()
        elif choice == "3":
            view_todo_ui()
        elif choice == "4":
            update_todo_ui()
        elif choice == "5":
            delete_todo_ui()
        elif choice == "6":
            print("Thank you for using the Todo Application. Goodbye!")
            break

        # Pause to let user see results before showing menu again
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()