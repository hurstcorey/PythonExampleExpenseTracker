# Personal Expense Tracker - Python Learning Project

## Overview
A command-line expense tracking application designed to teach Python programming concepts and best practices. This project demonstrates real-world patterns through an interactive, practical application.

## Project Structure
```
expense-tracker/
├── main.py                    # CLI interface and entry point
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

### Design Patterns
- **Single Responsibility**: Each module has one job
- **Dependency Injection**: FileHandler passed to ExpenseManager
- **Factory Methods**: `Expense.from_dict()` for object creation
- **Service Layer**: Business logic separated from UI

### Best Practices
- **PEP 8 Style**: Consistent formatting and naming
- **Docstrings**: Every function documented
- **Input Validation**: User input checked before processing
- **Private Methods**: Underscore prefix for internal methods
- **Main Guard**: `if __name__ == "__main__"` pattern

## How to Run
The application runs as a command-line interface:
```bash
python main.py
```

## Features
1. Add expenses with amount, description, and category
2. View all expenses sorted by date
3. Filter expenses by category
4. View spending summary with category breakdown
5. Search expenses by description
6. Delete expenses with confirmation

## Recent Changes
- **2026-01-31**: Initial project creation with full feature set

## User Preferences
- Educational focus: Code includes learning comments
- Real-world example: Practical expense tracking use case
- Clean architecture: Modular design with clear separation

## Development Notes
- Data persists to `data/expenses.json`
- Uses Python's built-in libraries only (no external dependencies)
- Console-based interactive menu system
