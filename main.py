"""
Personal Expense Tracker - Main Application

LEARNING CONCEPTS COVERED:
1. Command-Line Interface (CLI) - Interactive text-based programs
2. Input Validation - Checking user input for errors
3. Main Guard - The if __name__ == "__main__" pattern
4. While Loops - Creating interactive menu systems
5. String Formatting - Clean output for users

This is the entry point of our application. It ties together
all the modules we've created and provides a user interface.
"""

from datetime import datetime
from typing import Optional
from src.models.expense import Category
from src.services.expense_manager import ExpenseManager


def clear_screen() -> None:
    """
    Print empty lines to simulate clearing the screen.
    
    LEARNING: A simple way to improve CLI readability without
    using OS-specific commands.
    """
    print("\n" * 2)


def print_header(title: str) -> None:
    """
    Print a formatted header.
    
    LEARNING: Using string multiplication (*) to create
    repeated characters for visual formatting.
    """
    print("\n" + "=" * 50)
    print(f"  {title}")
    print("=" * 50)


def print_menu() -> None:
    """
    Display the main menu options.
    
    LEARNING: Triple-quoted strings (docstrings/multiline strings)
    are great for formatting menu text clearly in code.
    """
    print("""
    EXPENSE TRACKER MENU
    --------------------
    1. Add Expense
    2. View All Expenses
    3. View by Category
    4. View Summary
    5. Search Expenses
    6. Delete Expense
    7. Exit
    """)


def get_category_choice() -> Optional[Category]:
    """
    Display category options and get user selection.
    
    LEARNING: enumerate() gives us both the index and value
    when iterating. We use it here to number the menu options.
    
    Returns:
        Category if valid selection, None if cancelled
    """
    print("\nCategories:")
    categories = list(Category)
    
    for i, cat in enumerate(categories, 1):
        print(f"  {i}. {cat.value}")
    
    try:
        choice = int(input("\nSelect category (number): "))
        if 1 <= choice <= len(categories):
            return categories[choice - 1]
        print("Invalid selection.")
        return None
    except ValueError:
        print("Please enter a number.")
        return None


def get_amount() -> Optional[float]:
    """
    Get a valid amount from the user.
    
    LEARNING: Input validation with try/except ensures we get
    valid data before proceeding. Always validate user input!
    
    Returns:
        float if valid, None if invalid
    """
    try:
        amount = float(input("Enter amount ($): "))
        if amount <= 0:
            print("Amount must be positive.")
            return None
        return amount
    except ValueError:
        print("Please enter a valid number.")
        return None


def add_expense(manager: ExpenseManager) -> None:
    """
    Guide user through adding a new expense.
    
    LEARNING: Breaking down complex operations into steps
    makes the code more readable and easier to debug.
    """
    print_header("ADD NEW EXPENSE")
    
    amount = get_amount()
    if amount is None:
        return
    
    description = input("Enter description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return
    
    category = get_category_choice()
    if category is None:
        return
    
    try:
        expense = manager.add_expense(amount, description, category)
        print(f"\nExpense added successfully!")
        print(f"  {expense.format_display()}")
    except ValueError as e:
        print(f"Error: {e}")


def view_all_expenses(manager: ExpenseManager) -> None:
    """
    Display all expenses.
    
    LEARNING: Early return pattern - if there's nothing to show,
    return immediately instead of nesting everything in an if block.
    """
    print_header("ALL EXPENSES")
    
    expenses = manager.get_all_expenses()
    
    if not expenses:
        print("\nNo expenses recorded yet.")
        return
    
    print(f"\nTotal: {len(expenses)} expense(s)\n")
    
    for i, expense in enumerate(expenses, 1):
        print(f"  {i}. {expense.format_display()}")
        print(f"     ID: {expense.id[:8]}...")
    
    total = manager.get_total_spending()
    print(f"\n  TOTAL SPENDING: ${total:.2f}")


def view_by_category(manager: ExpenseManager) -> None:
    """
    Display expenses filtered by category.
    """
    print_header("VIEW BY CATEGORY")
    
    category = get_category_choice()
    if category is None:
        return
    
    expenses = manager.get_expenses_by_category(category)
    
    if not expenses:
        print(f"\nNo expenses in {category.value} category.")
        return
    
    print(f"\n{category.value} Expenses:")
    for expense in expenses:
        print(f"  - {expense.format_display()}")
    
    total = sum(e.amount for e in expenses)
    print(f"\n  Category Total: ${total:.2f}")


def view_summary(manager: ExpenseManager) -> None:
    """
    Display spending summary with category breakdown.
    
    LEARNING: This function demonstrates dictionary iteration
    and formatted output for reports.
    """
    print_header("SPENDING SUMMARY")
    
    total = manager.get_total_spending()
    spending = manager.get_spending_by_category()
    
    if total == 0:
        print("\nNo expenses to summarize.")
        return
    
    print(f"\n  Total Spending: ${total:.2f}")
    print(f"\n  By Category:")
    print("  " + "-" * 30)
    
    for category, amount in spending.items():
        percentage = (amount / total) * 100
        bar_length = int(percentage / 5)
        bar = "#" * bar_length
        print(f"  {category:15} ${amount:8.2f} ({percentage:5.1f}%) {bar}")


def search_expenses(manager: ExpenseManager) -> None:
    """
    Search expenses by description.
    """
    print_header("SEARCH EXPENSES")
    
    query = input("Enter search term: ").strip()
    if not query:
        print("Please enter a search term.")
        return
    
    results = manager.search_expenses(query)
    
    if not results:
        print(f"\nNo expenses found matching '{query}'.")
        return
    
    print(f"\nFound {len(results)} expense(s):")
    for expense in results:
        print(f"  - {expense.format_display()}")


def delete_expense(manager: ExpenseManager) -> None:
    """
    Delete an expense by ID.
    
    LEARNING: Confirmation before destructive actions is
    a good UX practice that prevents accidental data loss.
    """
    print_header("DELETE EXPENSE")
    
    expenses = manager.get_all_expenses()
    if not expenses:
        print("\nNo expenses to delete.")
        return
    
    print("\nRecent expenses:")
    for i, expense in enumerate(expenses[:10], 1):
        print(f"  {i}. {expense.format_display()}")
        print(f"     ID: {expense.id[:8]}...")
    
    expense_id = input("\nEnter expense ID (first 8 characters): ").strip()
    
    matching = [e for e in expenses if e.id.startswith(expense_id)]
    
    if not matching:
        print("No expense found with that ID.")
        return
    
    if len(matching) > 1:
        print("Multiple matches found. Please enter more characters.")
        return
    
    expense = matching[0]
    print(f"\nAbout to delete: {expense.format_display()}")
    confirm = input("Are you sure? (yes/no): ").strip().lower()
    
    if confirm == "yes":
        manager.delete_expense(expense.id)
        print("Expense deleted successfully!")
    else:
        print("Deletion cancelled.")


def main() -> None:
    """
    Main application loop.
    
    LEARNING: The main function ties everything together.
    It creates the manager, shows the menu, and handles
    user choices in a loop until they choose to exit.
    
    The while True loop with a break condition is a common
    pattern for interactive applications.
    """
    print("\n" + "=" * 50)
    print("   WELCOME TO EXPENSE TRACKER")
    print("   A Python Learning Project")
    print("=" * 50)
    
    manager = ExpenseManager()
    
    while True:
        print_menu()
        
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == "1":
            add_expense(manager)
        elif choice == "2":
            view_all_expenses(manager)
        elif choice == "3":
            view_by_category(manager)
        elif choice == "4":
            view_summary(manager)
        elif choice == "5":
            search_expenses(manager)
        elif choice == "6":
            delete_expense(manager)
        elif choice == "7":
            print("\nThank you for using Expense Tracker!")
            print("Your data has been saved. Goodbye!\n")
            break
        else:
            print("\nInvalid choice. Please enter 1-7.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    """
    LEARNING: The Main Guard
    
    This pattern checks if the script is being run directly (not imported).
    When you run: python main.py
        -> __name__ equals "__main__" -> main() runs
    When you import: from main import something
        -> __name__ equals "main" -> main() doesn't run automatically
    
    This is a Python best practice for all scripts!
    """
    main()
