# People Management Software

A simple command-line application for managing people's information.

## Features

- **Add People**: Create new person records with name, email, and optional phone number
- **View All People**: Display all people in the system
- **Search**: Find people by name or email
- **Update**: Modify existing person information
- **Delete**: Remove people from the system
- **Persistent Storage**: Data is automatically saved to a JSON file

## Requirements

- Python 3.6 or higher

## Installation

No installation required! Just clone the repository:

```bash
git clone <repository-url>
cd test
```

## Usage

Run the application:

```bash
python3 main.py
```

Or make it executable and run directly:

```bash
chmod +x main.py
./main.py
```

## How It Works

The application presents a menu with the following options:

1. **Add a new person** - Enter name, email, and optional phone number
2. **View all people** - Display all stored records
3. **Search for a person** - Search by name or email
4. **Update person information** - Modify existing records
5. **Delete a person** - Remove records from the system
6. **Exit** - Close the application

All data is automatically saved to `people_data.json` in the same directory.

## File Structure

- `main.py` - Main CLI application
- `people_manager.py` - Business logic for managing people
- `person.py` - Person model/class
- `people_data.json` - Data storage (created automatically)

## Examples

### Adding a Person
```
Enter name: John Doe
Enter email: john.doe@example.com
Enter phone (optional): 555-1234
```

### Searching
```
Enter search query: john
```

### Updating
```
Enter person ID: 1
New name [John Doe]: 
New email [john.doe@example.com]: john.d@example.com
New phone [555-1234]: 555-5678
```

## License

This is a simple demonstration project.
