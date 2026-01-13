"""People Manager for CRUD operations."""

import json
import os
from person import Person


class PeopleManager:
    """Manages a collection of people with persistence."""
    
    def __init__(self, data_file='people_data.json'):
        """
        Initialize the PeopleManager.
        
        Args:
            data_file: Path to the JSON file for data persistence
        """
        self.data_file = data_file
        self.people = {}
        self.next_id = 1
        self.load_data()
    
    def load_data(self):
        """Load people data from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.people = {
                        int(pid): Person.from_dict(person_data)
                        for pid, person_data in data.get('people', {}).items()
                    }
                    self.next_id = data.get('next_id', 1)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Warning: Could not load data file: {e}")
                self.people = {}
                self.next_id = 1
    
    def save_data(self):
        """Save people data to JSON file."""
        try:
            data = {
                'people': {
                    str(pid): person.to_dict()
                    for pid, person in self.people.items()
                },
                'next_id': self.next_id
            }
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except IOError as e:
            print(f"Error: Could not save data file: {e}")
    
    def add_person(self, name, email, phone=None):
        """
        Add a new person.
        
        Args:
            name: Person's name
            email: Person's email
            phone: Person's phone (optional)
            
        Returns:
            The created Person object
        """
        person = Person(self.next_id, name, email, phone)
        self.people[self.next_id] = person
        self.next_id += 1
        self.save_data()
        return person
    
    def get_person(self, person_id):
        """
        Get a person by ID.
        
        Args:
            person_id: ID of the person to retrieve
            
        Returns:
            Person object or None if not found
        """
        return self.people.get(person_id)
    
    def update_person(self, person_id, name=None, email=None, phone=None):
        """
        Update a person's information.
        
        Args:
            person_id: ID of the person to update
            name: New name (optional)
            email: New email (optional)
            phone: New phone (optional)
            
        Returns:
            True if updated, False if person not found
        """
        person = self.people.get(person_id)
        if not person:
            return False
        
        if name is not None:
            person.name = name
        if email is not None:
            person.email = email
        if phone is not None:
            person.phone = phone
        
        self.save_data()
        return True
    
    def delete_person(self, person_id):
        """
        Delete a person.
        
        Args:
            person_id: ID of the person to delete
            
        Returns:
            True if deleted, False if person not found
        """
        if person_id in self.people:
            del self.people[person_id]
            self.save_data()
            return True
        return False
    
    def list_all_people(self):
        """
        Get all people.
        
        Returns:
            List of all Person objects
        """
        return list(self.people.values())
    
    def search_people(self, query):
        """
        Search for people by name or email.
        
        Args:
            query: Search query string
            
        Returns:
            List of matching Person objects
        """
        query = query.lower()
        results = []
        for person in self.people.values():
            if (query in person.name.lower() or 
                query in person.email.lower()):
                results.append(person)
        return results
