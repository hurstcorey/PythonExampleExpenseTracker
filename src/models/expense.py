"""
Expense Model Module

LEARNING CONCEPTS COVERED:
1. Enums - A way to define a set of named constants
2. Dataclasses - A decorator that automatically generates __init__, __repr__, etc.
3. Type Hints - Annotations that specify what type a variable should be
4. UUID - Universally Unique Identifier for creating unique IDs
5. Datetime - Working with dates and times in Python
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional
import uuid


class Category(Enum):
    """
    Enum Example: Categories for expenses.
    
    LEARNING: Enums are perfect when you have a fixed set of options.
    They prevent typos and make code more readable than using strings.
    
    Usage:
        category = Category.FOOD
        print(category.value)  # Outputs: "Food"
    """
    FOOD = "Food"
    TRANSPORT = "Transport"
    ENTERTAINMENT = "Entertainment"
    UTILITIES = "Utilities"
    SHOPPING = "Shopping"
    HEALTH = "Health"
    OTHER = "Other"


@dataclass
class Expense:
    """
    Expense Data Class
    
    LEARNING: The @dataclass decorator automatically creates:
    - __init__() method to initialize the object
    - __repr__() method for a nice string representation
    - __eq__() method to compare two expenses
    
    This saves a lot of boilerplate code!
    
    Attributes:
        amount: The expense amount in dollars (must be positive)
        description: A brief description of the expense
        category: The type of expense (from Category enum)
        date: When the expense occurred (defaults to now)
        id: A unique identifier (automatically generated)
    
    Example:
        expense = Expense(
            amount=25.50,
            description="Lunch at cafe",
            category=Category.FOOD
        )
    """
    
    amount: float
    description: str
    category: Category
    date: datetime = field(default_factory=datetime.now)
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    
    def __post_init__(self) -> None:
        """
        LEARNING: __post_init__ runs after the dataclass __init__.
        Perfect for validation logic!
        
        This method validates that:
        - Amount is positive
        - Description is not empty
        """
        if self.amount <= 0:
            raise ValueError("Amount must be positive")
        if not self.description.strip():
            raise ValueError("Description cannot be empty")
    
    def to_dict(self) -> dict:
        """
        Convert expense to a dictionary for JSON serialization.
        
        LEARNING: JSON can't directly handle Python objects like 
        datetime or Enum. We need to convert them to basic types
        (strings, numbers, lists, dicts) first.
        
        Returns:
            dict: A dictionary representation of the expense
        """
        return {
            "id": self.id,
            "amount": self.amount,
            "description": self.description,
            "category": self.category.value,
            "date": self.date.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Expense":
        """
        Create an Expense from a dictionary.
        
        LEARNING: @classmethod is a decorator that lets you define 
        methods that work on the class itself, not an instance.
        'cls' refers to the class (like 'self' refers to an instance).
        
        This is a common pattern called a "factory method" - it creates
        objects from different data sources.
        
        Args:
            data: Dictionary containing expense data
            
        Returns:
            Expense: A new Expense instance
        """
        category = Category(data["category"])
        
        date = datetime.fromisoformat(data["date"])
        
        return cls(
            id=data["id"],
            amount=data["amount"],
            description=data["description"],
            category=category,
            date=date
        )
    
    def format_display(self) -> str:
        """
        Format expense for display to user.
        
        LEARNING: f-strings (formatted string literals) are the 
        modern way to embed expressions in strings.
        The :.2f formats a float to 2 decimal places.
        
        Returns:
            str: Formatted string for display
        """
        date_str = self.date.strftime("%Y-%m-%d")
        return f"${self.amount:.2f} - {self.description} [{self.category.value}] ({date_str})"
