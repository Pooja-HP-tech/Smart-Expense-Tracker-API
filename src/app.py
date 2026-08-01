from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)



BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "expenses.json")


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


@app.route("/")
def home():
    return jsonify({"message": "Expense Tracker API Running"})


@app.route("/expenses", methods=["POST"])
def add_expense():
    data = request.json

    required_fields = ["id", "title", "amount", "category", "date"]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"{field} is required"}), 400

    expenses = load_expenses()

    expenses.append(data)

    save_expenses(expenses)

    return jsonify({
        "message": "Expense added successfully",
        "expense": data
    }), 201


@app.route("/expenses", methods=["GET"])
def get_expenses():
    return jsonify(load_expenses())


@app.route("/expenses/category/<category>", methods=["GET"])
def get_by_category(category):
    expenses = load_expenses()

    filtered = [
        expense for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    return jsonify(filtered)


@app.route("/expenses/total", methods=["GET"])
def total_expenses():
    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    return jsonify({
        "total_expenses": total
    })


@app.route("/expenses/total/<category>", methods=["GET"])
def total_by_category(category):
    expenses = load_expenses()

    total = sum(
        expense["amount"]
        for expense in expenses
        if expense["category"].lower() == category.lower()
    )

    return jsonify({
        "category": category,
        "total": total
    })


@app.route("/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    expenses = load_expenses()

    updated = [
        expense for expense in expenses
        if expense["id"] != expense_id
    ]

    if len(updated) == len(expenses):
        return jsonify({"error": "Expense not found"}), 404

    save_expenses(updated)

    return jsonify({
        "message": "Expense deleted successfully"
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)