"""
File Handler Module

LEARNING CONCEPTS COVERED:
1. File I/O - Reading and writing files in Python
2. JSON - JavaScript Object Notation for data storage
3. Context Managers - The 'with' statement for safe file handling
4. Exception Handling - Try/except blocks for error management
5. Path handling - Working with file paths safely
"""

import json
import os
from typing import List
from src.models.expense import Expense


class FileHandler:
    """
    Handles saving and loading expenses to/from JSON files.
    
    LEARNING: This class demonstrates the Single Responsibility Principle -
    it only handles file operations, nothing else. This makes the code
    easier to maintain and test.
    
    Attributes:
        filepath: Path to the JSON file for storing data
    """
    
    def __init__(self, filepath: str = "data/expenses.json") -> None:
        """
        Initialize the file handler.
        
        LEARNING: Default parameters make the class flexible.
        Users can specify a custom path or use the default.
        
        Args:
            filepath: Path where expense data will be stored
        """
        self.filepath = filepath
        self._ensure_directory_exists()
    
    def _ensure_directory_exists(self) -> None:
        """
        Create the directory for the data file if it doesn't exist.
        
        LEARNING: 
        - Methods starting with underscore (_) are "private" by convention.
          They're meant for internal use only.
        - os.path.dirname() extracts the directory from a filepath
        - os.makedirs() creates directories, exist_ok=True prevents errors
          if the directory already exists
        """
        directory = os.path.dirname(self.filepath)
        if directory:
            os.makedirs(directory, exist_ok=True)
    
    def save_expenses(self, expenses: List[Expense]) -> None:
        """
        Save a list of expenses to the JSON file.
        
        LEARNING: The 'with' statement (context manager) ensures the file
        is properly closed even if an error occurs. Always use 'with' 
        when working with files!
        
        The pattern here:
        1. Convert each Expense object to a dictionary
        2. Create a list of these dictionaries
        3. Write the list as JSON to the file
        
        Args:
            expenses: List of Expense objects to save
        """
        data = [expense.to_dict() for expense in expenses]
        
        with open(self.filepath, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)
    
    def load_expenses(self) -> List[Expense]:
        """
        Load expenses from the JSON file.
        
        LEARNING: Exception handling with try/except lets us handle
        errors gracefully instead of crashing the program.
        
        We handle two specific cases:
        - FileNotFoundError: File doesn't exist yet (return empty list)
        - json.JSONDecodeError: File is corrupted (return empty list)
        
        Returns:
            List[Expense]: List of loaded expenses, or empty list if file
                          doesn't exist or is invalid
        """
        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                data = json.load(file)
                return [Expense.from_dict(item) for item in data]
        
        except FileNotFoundError:
            return []
        
        except json.JSONDecodeError:
            print("Warning: Data file is corrupted. Starting fresh.")
            return []
    
    def file_exists(self) -> bool:
        """
        Check if the data file exists.
        
        LEARNING: os.path.exists() is a simple way to check
        if a file or directory exists.
        
        Returns:
            bool: True if file exists, False otherwise
        """
        return os.path.exists(self.filepath)
    
    def delete_file(self) -> bool:
        """
        Delete the data file (for testing/reset purposes).
        
        LEARNING: os.remove() deletes a file. We wrap it in
        try/except to handle the case where the file doesn't exist.
        
        Returns:
            bool: True if file was deleted, False if it didn't exist
        """
        try:
            os.remove(self.filepath)
            return True
        except FileNotFoundError:
            return False
