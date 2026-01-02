#!/usr/bin/env python3
"""
Test script for the Todo Application.
This script tests all functionality without user interaction.
"""

from todo import create_todo, list_todos, get_todo_by_id, update_todo, delete_todo, create_todo_storage


def test_todo_functionality():
    """Test all todo functionality."""
    print("Testing Todo Application functionality...")

    # Initialize storage
    create_todo_storage()

    # Test 1: Create a new todo
    print("\n1. Testing create_todo...")
    try:
        todo1 = create_todo("Test todo 1", "This is a test description", "pending")
        print(f"✓ Created todo with ID: {todo1.id}, Title: {todo1.title}")
    except Exception as e:
        print(f"✗ Error creating todo: {e}")
        return False

    # Test 2: List todos
    print("\n2. Testing list_todos...")
    try:
        todos = list_todos()
        print(f"✓ Found {len(todos)} todos")
        for todo in todos:
            print(f"  - ID: {todo.id}, Title: {todo.title}, Status: {todo.status}")
    except Exception as e:
        print(f"✗ Error listing todos: {e}")
        return False

    # Test 3: Get a specific todo
    print("\n3. Testing get_todo_by_id...")
    try:
        retrieved_todo = get_todo_by_id(todo1.id)
        if retrieved_todo:
            print(f"✓ Retrieved todo - ID: {retrieved_todo.id}, Title: {retrieved_todo.title}")
        else:
            print("✗ Failed to retrieve todo by ID")
            return False
    except Exception as e:
        print(f"✗ Error getting todo by ID: {e}")
        return False

    # Test 4: Update a todo
    print("\n4. Testing update_todo...")
    try:
        success = update_todo(todo1.id, title="Updated test todo", status="completed")
        if success:
            updated_todo = get_todo_by_id(todo1.id)
            print(f"✓ Updated todo - ID: {updated_todo.id}, Title: {updated_todo.title}, Status: {updated_todo.status}")
        else:
            print("✗ Failed to update todo")
            return False
    except Exception as e:
        print(f"✗ Error updating todo: {e}")
        return False

    # Test 5: Create another todo and delete it
    print("\n5. Testing delete_todo...")
    try:
        todo2 = create_todo("Todo to delete", "This will be deleted", "pending")
        print(f"✓ Created todo to delete with ID: {todo2.id}")

        delete_success = delete_todo(todo2.id)
        if delete_success:
            print("✓ Successfully deleted todo")

            # Verify it's gone
            deleted_todo = get_todo_by_id(todo2.id)
            if deleted_todo is None:
                print("✓ Verified todo is deleted")
            else:
                print("✗ Todo still exists after deletion")
                return False
        else:
            print("✗ Failed to delete todo")
            return False
    except Exception as e:
        print(f"✗ Error testing delete functionality: {e}")
        return False

    print("\n✓ All tests passed! Todo functionality is working correctly.")
    return True


if __name__ == "__main__":
    test_todo_functionality()