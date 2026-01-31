"""
Expense Tracker - Flask Web Application

LEARNING CONCEPTS COVERED:
1. Flask Framework - A lightweight Python web framework
2. REST APIs - Creating endpoints for Create, Read, Update, Delete operations
3. JSON Responses - Returning data in JSON format for APIs
4. Jinja2 Templates - Rendering HTML with dynamic data
5. HTTP Methods - GET, POST, DELETE for different operations
6. Error Handling - Returning appropriate HTTP status codes
7. CORS-like patterns - Handling web requests properly

This file serves as the web interface, connecting the browser to our
existing expense management logic.
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from datetime import datetime
from src.models.expense import Category, Expense
from src.services.expense_manager import ExpenseManager

app = Flask(__name__)

app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0

manager = ExpenseManager()


@app.route("/")
def index():
    """
    Home page - displays all expenses and the add form.
    
    LEARNING: Flask uses decorators (@app.route) to map URLs to functions.
    The function returns what the user sees - either HTML from a template
    or JSON data for API calls.
    """
    expenses = manager.get_all_expenses()
    categories = [cat.value for cat in Category]
    total = manager.get_total_spending()
    spending_by_category = manager.get_spending_by_category()
    
    return render_template(
        "index.html",
        expenses=expenses,
        categories=categories,
        total=total,
        spending_by_category=spending_by_category
    )


@app.route("/api/expenses", methods=["GET"])
def api_get_expenses():
    """
    API Endpoint: Get all expenses.
    
    LEARNING: REST APIs return JSON data that can be consumed by
    JavaScript frontends, mobile apps, or other services.
    
    Returns:
        JSON array of all expenses
    """
    expenses = manager.get_all_expenses()
    return jsonify([e.to_dict() for e in expenses])


@app.route("/api/expenses", methods=["POST"])
def api_add_expense():
    """
    API Endpoint: Add a new expense.
    
    LEARNING: POST requests typically contain data in the request body.
    We use request.json to parse JSON data, or request.form for form data.
    
    Expected JSON body:
        {
            "amount": 25.50,
            "description": "Lunch",
            "category": "Food"
        }
    
    Returns:
        JSON object of the created expense with 201 status
    """
    try:
        if request.is_json:
            data = request.json
        else:
            data = request.form
        
        amount = float(data.get("amount", 0))
        description = data.get("description", "").strip()
        category_str = data.get("category", "Other")
        
        try:
            category = Category(category_str)
        except ValueError:
            category = Category.OTHER
        
        expense = manager.add_expense(amount, description, category)
        
        if request.is_json:
            return jsonify(expense.to_dict()), 201
        else:
            return redirect(url_for("index"))
            
    except ValueError as e:
        if request.is_json:
            return jsonify({"error": str(e)}), 400
        else:
            return redirect(url_for("index"))


@app.route("/api/expenses/<expense_id>", methods=["GET"])
def api_get_expense(expense_id: str):
    """
    API Endpoint: Get a single expense by ID.
    
    LEARNING: URL parameters like <expense_id> are passed to the function.
    We use them to identify specific resources.
    
    Args:
        expense_id: The unique identifier for the expense
        
    Returns:
        JSON object of the expense, or 404 if not found
    """
    expense = manager.get_expense_by_id(expense_id)
    
    if expense:
        return jsonify(expense.to_dict())
    else:
        return jsonify({"error": "Expense not found"}), 404


@app.route("/api/expenses/<expense_id>", methods=["DELETE"])
def api_delete_expense(expense_id: str):
    """
    API Endpoint: Delete an expense.
    
    LEARNING: DELETE is the HTTP method for removing resources.
    We return 204 (No Content) on success, 404 if not found.
    
    Args:
        expense_id: The unique identifier for the expense to delete
        
    Returns:
        Empty response with 204 on success, 404 if not found
    """
    success = manager.delete_expense(expense_id)
    
    if success:
        return "", 204
    else:
        return jsonify({"error": "Expense not found"}), 404


@app.route("/api/expenses/<expense_id>", methods=["PUT", "PATCH"])
def api_update_expense(expense_id: str):
    """
    API Endpoint: Update an existing expense.
    
    LEARNING: PUT typically replaces the entire resource, while PATCH
    does a partial update. We support both for flexibility, treating
    them the same way (partial updates).
    
    Expected JSON body (all fields optional):
        {
            "amount": 30.00,
            "description": "Updated description",
            "category": "Food"
        }
    
    Args:
        expense_id: The unique identifier for the expense to update
        
    Returns:
        JSON object of the updated expense, or 404 if not found
    """
    try:
        data = request.json or {}
        
        amount = data.get("amount")
        if amount is not None:
            amount = float(amount)
        
        description = data.get("description")
        
        category = None
        category_str = data.get("category")
        if category_str:
            try:
                category = Category(category_str)
            except ValueError:
                return jsonify({"error": f"Invalid category: {category_str}"}), 400
        
        expense = manager.update_expense(expense_id, amount, description, category)
        
        if expense:
            return jsonify(expense.to_dict())
        else:
            return jsonify({"error": "Expense not found"}), 404
            
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/delete/<expense_id>", methods=["POST"])
def delete_expense_form(expense_id: str):
    """
    Form-based delete endpoint (for non-JavaScript browsers).
    
    LEARNING: HTML forms can only send GET and POST requests.
    For DELETE operations in forms, we create a separate POST endpoint.
    """
    manager.delete_expense(expense_id)
    return redirect(url_for("index"))


@app.route("/api/expenses/category/<category>", methods=["GET"])
def api_get_by_category(category: str):
    """
    API Endpoint: Get expenses filtered by category.
    
    LEARNING: Query parameters and URL segments can filter data.
    This endpoint demonstrates filtering a collection.
    
    Args:
        category: The category name to filter by
        
    Returns:
        JSON array of matching expenses
    """
    try:
        cat = Category(category)
        expenses = manager.get_expenses_by_category(cat)
        return jsonify([e.to_dict() for e in expenses])
    except ValueError:
        return jsonify({"error": f"Invalid category: {category}"}), 400


@app.route("/api/expenses/search", methods=["GET"])
def api_search_expenses():
    """
    API Endpoint: Search expenses by description.
    
    LEARNING: Query parameters (like ?q=lunch) are accessed via
    request.args. This is common for search and filter operations.
    
    Query Parameters:
        q: The search term
        
    Returns:
        JSON array of matching expenses
    """
    query = request.args.get("q", "")
    
    if not query:
        return jsonify({"error": "Search query required"}), 400
    
    expenses = manager.search_expenses(query)
    return jsonify([e.to_dict() for e in expenses])


@app.route("/api/summary", methods=["GET"])
def api_get_summary():
    """
    API Endpoint: Get spending summary.
    
    LEARNING: Aggregation endpoints return computed/summarized data
    rather than raw records. Useful for dashboards and reports.
    
    Returns:
        JSON object with total and category breakdown
    """
    return jsonify({
        "total": manager.get_total_spending(),
        "by_category": manager.get_spending_by_category(),
        "expense_count": len(manager.expenses)
    })


@app.after_request
def add_header(response):
    """
    LEARNING: This hook runs after every request to modify the response.
    We use it to disable caching so changes appear immediately.
    """
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


if __name__ == "__main__":
    """
    LEARNING: Run the Flask development server.
    
    - host="0.0.0.0" makes the server accessible from any network interface
    - port=5000 is the default Flask port (and Replit's exposed port)
    - debug=True enables auto-reload and detailed error pages
    """
    app.run(host="0.0.0.0", port=5000, debug=True)
