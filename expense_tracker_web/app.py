from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            category TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def index():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    if request.method == "POST":
        amount = request.form["amount"]
        category = request.form["category"]
        cursor.execute(
            "INSERT INTO expenses (amount, category) VALUES (?, ?)",
            (amount, category)
        )
        conn.commit()
        return redirect("/")

    cursor.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()
    total = sum(expense[1] for expense in expenses)

    conn.close()
    return render_template("index.html", expenses=expenses, total=total)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
