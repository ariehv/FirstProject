from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

# Temporary in-memory database for our expenses
expenses = [
    {"item": "Groceries", "amount": 50.0},
    {"item": "Coffee", "amount": 4.50}
]

# This is the raw HTML template that Flask will render into a visual webpage
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Budget Tracker</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f4f4f9; color: #333; }
        .container { max-width: 500px; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
        h1 { color: #4A90E2; }
        ul { list-style-type: none; padding: 0; }
        li { background: #eee; margin: 5px 0; padding: 10px; border-radius: 4px; display: flex; justify-content: space-between; }
        input[type="text"], input[type="number"] { width: 45%; padding: 8px; margin-bottom: 10px; }
        button { background: #4A90E2; color: white; padding: 10px; border: none; border-radius: 4px; cursor: pointer; width: 100%; }
        button:hover { background: #357ABD; }
        .total { font-weight: bold; font-size: 1.2em; margin-top: 20px; color: #2ECC71; }
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 Personal Budget Tracker</h1>
        
        <h3>Add New Expense</h3>
        <form action="/add" method="POST">
            <input type="text" name="item_name" placeholder="Expense name (e.g., Gas)" required>
            <input type="number" step="0.01" name="amount" placeholder="Amount ($)" required>
            <button type="submit">Add Expense</button>
        </form>

        <h3>Current Expenses</h3>
        <ul>
            {% for expense in expenses %}
                <li>
                    <span>{{ expense.item }}</span>
                    <span>${{ "%.2f"|format(expense.amount) }}</span>
                </li>
            {% endfor %}
        </ul>
        
        <div class="total">
            Total Spent: ${{ "%.2f"|format(total_spent) }}
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    """The homepage route. Calculates totals and displays the HTML."""
    total = sum(expense['amount'] for expense in expenses)
    # render_template_string safe-injects our Python variables into the HTML string
    return render_template_string(HTML_TEMPLATE, expenses=expenses, total_spent=total)

@app.route('/add', methods=['POST'])
def add_expense():
    """Handles data submission from the HTML form."""
    # Pull data out of the incoming browser form
    name = request.form.get('item_name')
    amount_str = request.form.get('amount')
    
    if name and amount_str:
        try:
            expenses.append({
                "item": name,
                "amount": float(amount_str)
            })
        except ValueError:
            pass # Handle bad data silently for this simple example
            
    # Tell the browser to refresh back to the homepage
    return redirect('/')

if __name__ == '__main__':
    # Start the local development web server
    app.run(debug=True)
