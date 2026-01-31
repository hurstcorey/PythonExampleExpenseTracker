# Personal Expense Tracker - Python Learning Project

## Overview
A web-based expense tracking application designed to teach Python programming concepts and best practices. This project demonstrates real-world patterns using Flask for web development, along with an interactive CLI version.

## Project Structure
```
expense-tracker/
├── app.py                     # Flask web application (APIs + frontend)
├── main.py                    # CLI interface (original terminal version)
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── expense.py         # Expense dataclass and Category enum
│   ├── storage/
│   │   ├── __init__.py
│   │   └── file_handler.py    # JSON file persistence
│   └── services/
│       ├── __init__.py
│       └── expense_manager.py # Business logic layer
├── templates/
│   └── index.html             # Jinja2 HTML template
├── static/
│   └── style.css              # CSS styling
├── data/
│   └── expenses.json          # Data storage (auto-created)
└── replit.md                  # This documentation
```

## Python Concepts Demonstrated

### Core Language Features
- **Type Hints**: All functions include type annotations
- **Dataclasses**: Automatic boilerplate code generation
- **Enums**: Type-safe category constants
- **List Comprehensions**: Pythonic filtering and transformation
- **Exception Handling**: Graceful error management
- **Context Managers**: Safe file handling with `with` statements

### Flask Web Framework
- **Routes & Decorators**: URL mapping with @app.route
- **Jinja2 Templates**: Dynamic HTML rendering
- **REST API Endpoints**: JSON-based CRUD operations
- **Form Handling**: Processing POST requests
- **HTTP Methods**: GET, POST, DELETE for different actions
- **Request/Response**: Handling web requests and returning JSON

### Design Patterns
- **Single Responsibility**: Each module has one job
- **Dependency Injection**: FileHandler passed to ExpenseManager
- **Factory Methods**: `Expense.from_dict()` for object creation
- **Service Layer**: Business logic separated from UI

### Best Practices
- **PEP 8 Style**: Consistent formatting and naming
- **Docstrings**: Every function documented with learning notes
- **Input Validation**: User input checked before processing
- **Private Methods**: Underscore prefix for internal methods
- **Main Guard**: `if __name__ == "__main__"` pattern

## How to Run

### Web Application (Flask)
```bash
python app.py
```
Opens at http://localhost:5000

### Command Line Interface
```bash
python main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Web interface (HTML) |
| GET | `/api/expenses` | Get all expenses (JSON) |
| POST | `/api/expenses` | Add new expense |
| GET | `/api/expenses/<id>` | Get single expense |
| PUT/PATCH | `/api/expenses/<id>` | Update expense |
| DELETE | `/api/expenses/<id>` | Delete expense |
| GET | `/api/expenses/category/<cat>` | Filter by category |
| GET | `/api/expenses/search?q=term` | Search expenses |
| GET | `/api/summary` | Get spending summary |

## Features
1. Add expenses with amount, description, and category
2. View all expenses sorted by date
3. Filter expenses by category
4. View spending summary with category breakdown
5. Search expenses by description
6. Delete expenses with confirmation
7. REST API for programmatic access

## Recent Changes
- **2026-01-31**: Added Flask web frontend and REST API
- **2026-01-31**: Initial project creation with CLI version

## User Preferences
- Educational focus: Code includes learning comments
- Real-world example: Practical expense tracking use case
- Clean architecture: Modular design with clear separation
- Web + CLI: Both interfaces available

## Development Notes
- Data persists to `data/expenses.json`
- Flask runs on port 5000
- Uses Python's built-in libraries plus Flask
- Both web and CLI share the same business logic
