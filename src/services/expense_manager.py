"""
Expense Manager Module

LEARNING CONCEPTS COVERED:
1. Business Logic Layer - Separating logic from storage and UI
2. List Comprehensions - Pythonic way to filter and transform data
3. Dictionary Operations - Aggregating and grouping data
4. Optional Types - Handling values that might not exist
5. Method Chaining - Designing clean, readable APIs
"""

from datetime import datetime
from typing import Any, List, Optional, Dict
from src.models.expense import Expense, Category
from src.storage.file_handler import FileHandler


class ExpenseManager:
    """
    Manages expense operations and business logic.
    
    LEARNING: This class follows the "Manager" or "Service" pattern.
    It coordinates between the data model (Expense) and storage
    (FileHandler), containing all the business rules.
    
    Benefits of this pattern:
    - Easy to test (you can mock the FileHandler)
    - Easy to change storage (swap JSON for database later)
    - All business logic in one place
    """
    
    def __init__(self, file_handler: Optional[FileHandler] = None) -> None:
        """
        Initialize the expense manager.
        
        LEARNING: Dependency Injection - We accept a FileHandler as a 
        parameter instead of creating it internally. This makes the class:
        - More testable (pass a mock FileHandler in tests)
        - More flexible (use different storage implementations)
        
        Args:
            file_handler: Optional FileHandler instance (creates default if None)
        """
        self.file_handler = file_handler or FileHandler()
        self.expenses: List[Expense] = self.file_handler.load_expenses()
    
    def add_expense(self, amount: float, description: str, category: Category, 
                    date: Optional[datetime] = None) -> Expense:
        """
        Add a new expense.
        
        LEARNING: This method shows how to handle optional parameters.
        If date is None, we use the current time.
        
        Args:
            amount: Expense amount in dollars
            description: What the expense was for
            category: Category enum value
            date: Optional date (defaults to now)
            
        Returns:
            Expense: The newly created expense
            
        Raises:
            ValueError: If amount or description is invalid
        """
        expense = Expense(
            amount=amount,
            description=description,
            category=category,
            date=date or datetime.now()
        )
        
        self.expenses.append(expense)
        
        self._save()
        
        return expense
    
    def get_all_expenses(self) -> List[Expense]:
        """
        Get all expenses, sorted by date (newest first).
        
        LEARNING: The sorted() function with key parameter lets us
        sort by any attribute. reverse=True gives descending order.
        
        Returns:
            List[Expense]: All expenses sorted by date
        """
        return sorted(self.expenses, key=lambda e: e.date, reverse=True)
    
    def get_expense_by_id(self, expense_id: str) -> Optional[Expense]:
        """
        Find an expense by its ID.
        
        LEARNING: The next() function with a generator expression
        is a clean way to find a single item. The second argument
        (None) is returned if no match is found.
        
        Args:
            expense_id: The unique ID of the expense
            
        Returns:
            Expense if found, None otherwise
        """
        return next(
            (expense for expense in self.expenses if expense.id == expense_id),
            None
        )
    
    def delete_expense(self, expense_id: str) -> bool:
        """
        Delete an expense by ID.
        
        LEARNING: List comprehensions can filter items efficiently.
        We create a new list excluding the expense to delete.
        
        Args:
            expense_id: The ID of the expense to delete
            
        Returns:
            bool: True if expense was found and deleted
        """
        original_count = len(self.expenses)
        self.expenses = [e for e in self.expenses if e.id != expense_id]
        
        if len(self.expenses) < original_count:
            self._save()
            return True
        return False
    
    def update_expense(self, expense_id: str, amount: Optional[float] = None,
                       description: Optional[str] = None,
                       category: Optional[Category] = None) -> Optional[Expense]:
        """
        Update an existing expense.
        
        LEARNING: Optional parameters allow partial updates. We only
        modify fields that are provided (not None). This is a common
        pattern for PATCH-style updates in REST APIs.
        
        Args:
            expense_id: The ID of the expense to update
            amount: New amount (optional)
            description: New description (optional)
            category: New category (optional)
            
        Returns:
            Updated Expense if found, None otherwise
        """
        expense = self.get_expense_by_id(expense_id)
        
        if expense is None:
            return None
        
        if amount is not None:
            if amount <= 0:
                raise ValueError("Amount must be positive")
            expense.amount = amount
        
        if description is not None:
            if not description.strip():
                raise ValueError("Description cannot be empty")
            expense.description = description.strip()
        
        if category is not None:
            expense.category = category
        
        self._save()
        return expense
    
    def get_expenses_by_category(self, category: Category) -> List[Expense]:
        """
        Filter expenses by category.
        
        LEARNING: List comprehensions with conditions are very powerful.
        [x for x in list if condition] filters the list.
        
        Args:
            category: The category to filter by
            
        Returns:
            List[Expense]: Expenses matching the category
        """
        return [e for e in self.expenses if e.category == category]
    
    def get_total_spending(self) -> float:
        """
        Calculate total spending across all expenses.
        
        LEARNING: The sum() function with a generator expression
        is the Pythonic way to sum values from objects.
        
        Returns:
            float: Total amount spent
        """
        return sum(expense.amount for expense in self.expenses)
    
    def get_spending_by_category(self) -> Dict[str, float]:
        """
        Get total spending grouped by category.
        
        LEARNING: This method shows how to build a dictionary
        by iterating and accumulating values. We use .get()
        with a default value to handle missing keys.
        
        Returns:
            Dict[str, float]: Category name -> total amount
        """
        spending: Dict[str, float] = {}
        
        for expense in self.expenses:
            category_name = expense.category.value
            spending[category_name] = spending.get(category_name, 0) + expense.amount
        
        return dict(sorted(spending.items(), key=lambda x: x[1], reverse=True))
    
    def get_monthly_summary(self, year: int, month: int) -> Dict[str, Any]:
        """
        Get a summary for a specific month.
        
        LEARNING: This method demonstrates filtering by date components
        and aggregating data into a summary dictionary.
        
        Args:
            year: The year (e.g., 2024)
            month: The month (1-12)
            
        Returns:
            Dict containing: expenses list, total, and category breakdown
        """
        monthly_expenses = [
            e for e in self.expenses
            if e.date.year == year and e.date.month == month
        ]
        
        category_totals: Dict[str, float] = {}
        for expense in monthly_expenses:
            cat = expense.category.value
            category_totals[cat] = category_totals.get(cat, 0) + expense.amount
        
        return {
            "year": year,
            "month": month,
            "expense_count": len(monthly_expenses),
            "total": sum(e.amount for e in monthly_expenses),
            "by_category": category_totals,
            "expenses": monthly_expenses
        }
    
    def search_expenses(self, query: str) -> List[Expense]:
        """
        Search expenses by description.
        
        LEARNING: Case-insensitive search using .lower() on both
        the query and the description being searched.
        
        Args:
            query: Search term to find in descriptions
            
        Returns:
            List[Expense]: Expenses matching the search
        """
        query_lower = query.lower()
        return [
            e for e in self.expenses
            if query_lower in e.description.lower()
        ]
    
    def _save(self) -> None:
        """
        Save expenses to file.
        
        LEARNING: Private method (underscore prefix) that handles
        persistence. Called automatically after any change.
        """
        self.file_handler.save_expenses(self.expenses)
