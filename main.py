#!/usr/bin/env python3
"""Main CLI application for People Management Software."""

import sys
from people_manager import PeopleManager


def print_menu():
    """Display the main menu."""
    print("\n" + "="*50)
    print("  PEOPLE MANAGEMENT SOFTWARE")
    print("="*50)
    print("1. Add a new person")
    print("2. View all people")
    print("3. Search for a person")
    print("4. Update person information")
    print("5. Delete a person")
    print("6. Exit")
    print("="*50)


def add_person(manager):
    """Add a new person interactively."""
    print("\n--- Add New Person ---")
    name = input("Enter name: ").strip()
    if not name:
        print("Error: Name cannot be empty!")
        return
    
    email = input("Enter email: ").strip()
    if not email:
        print("Error: Email cannot be empty!")
        return
    
    phone = input("Enter phone (optional, press Enter to skip): ").strip()
    phone = phone if phone else None
    
    person = manager.add_person(name, email, phone)
    print(f"\n✓ Successfully added: {person}")


def view_all_people(manager):
    """Display all people."""
    print("\n--- All People ---")
    people = manager.list_all_people()
    if not people:
        print("No people found in the system.")
    else:
        for person in people:
            print(person)


def search_people(manager):
    """Search for people."""
    print("\n--- Search People ---")
    query = input("Enter search query (name or email): ").strip()
    if not query:
        print("Error: Search query cannot be empty!")
        return
    
    results = manager.search_people(query)
    if not results:
        print(f"No results found for '{query}'")
    else:
        print(f"\nFound {len(results)} result(s):")
        for person in results:
            print(person)


def update_person(manager):
    """Update a person's information."""
    print("\n--- Update Person ---")
    try:
        person_id = int(input("Enter person ID: ").strip())
    except ValueError:
        print("Error: Invalid ID!")
        return
    
    person = manager.get_person(person_id)
    if not person:
        print(f"Error: Person with ID {person_id} not found!")
        return
    
    print(f"\nCurrent information: {person}")
    print("(Press Enter to keep current value)")
    
    name = input(f"New name [{person.name}]: ").strip()
    email = input(f"New email [{person.email}]: ").strip()
    phone = input(f"New phone [{person.phone or 'None'}]: ").strip()
    
    manager.update_person(
        person_id,
        name=name if name else None,
        email=email if email else None,
        phone=phone if phone else None
    )
    
    updated_person = manager.get_person(person_id)
    print(f"\n✓ Successfully updated: {updated_person}")


def delete_person(manager):
    """Delete a person."""
    print("\n--- Delete Person ---")
    try:
        person_id = int(input("Enter person ID to delete: ").strip())
    except ValueError:
        print("Error: Invalid ID!")
        return
    
    person = manager.get_person(person_id)
    if not person:
        print(f"Error: Person with ID {person_id} not found!")
        return
    
    print(f"\nAre you sure you want to delete: {person}")
    confirm = input("Type 'yes' to confirm: ").strip().lower()
    
    if confirm == 'yes':
        manager.delete_person(person_id)
        print(f"\n✓ Successfully deleted person with ID {person_id}")
    else:
        print("Deletion cancelled.")


def main():
    """Main application loop."""
    manager = PeopleManager()
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            add_person(manager)
        elif choice == '2':
            view_all_people(manager)
        elif choice == '3':
            search_people(manager)
        elif choice == '4':
            update_person(manager)
        elif choice == '5':
            delete_person(manager)
        elif choice == '6':
            print("\nThank you for using People Management Software!")
            print("Goodbye!\n")
            sys.exit(0)
        else:
            print("\nError: Invalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
