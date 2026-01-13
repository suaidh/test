"""Person model for the People management software."""


class Person:
    """Represents a person with basic information."""
    
    def __init__(self, person_id, name, email, phone=None):
        """
        Initialize a Person.
        
        Args:
            person_id: Unique identifier for the person
            name: Full name of the person
            email: Email address
            phone: Phone number (optional)
        """
        self.id = person_id
        self.name = name
        self.email = email
        self.phone = phone
    
    def to_dict(self):
        """Convert person to dictionary for serialization."""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a Person from a dictionary."""
        return cls(
            person_id=data['id'],
            name=data['name'],
            email=data['email'],
            phone=data.get('phone')
        )
    
    def __str__(self):
        """String representation of the person."""
        phone_str = f", Phone: {self.phone}" if self.phone else ""
        return f"ID: {self.id}, Name: {self.name}, Email: {self.email}{phone_str}"
