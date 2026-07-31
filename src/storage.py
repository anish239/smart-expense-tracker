import json
from pathlib import Path
from typing import Any

# Path to the JSON file
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "expenses.json"


def load_expenses() -> list[dict[str, Any]]:
    """Load all expenses from the JSON file."""
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_expenses(expenses: list[dict[str, Any]]) -> None:
    """Save the list of expenses to the JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def get_next_id(expenses: list[dict[str, Any]]) -> int:
    """Generate the next expense ID."""
    if not expenses:
        return 1
    return max(expense["id"] for expense in expenses) + 1


def add_expense(expense: dict[str, Any]) -> dict[str, Any]:
    """Add a new expense."""
    expenses = load_expenses()

    new_expense = {
        "id": get_next_id(expenses),
        **expense
    }

    expenses.append(new_expense)
    save_expenses(expenses)

    return new_expense


def get_all_expenses() -> list[dict[str, Any]]:
    """Return all expenses."""
    return load_expenses()


def get_expenses_by_category(category: str) -> list[dict[str, Any]]:
    """Return expenses matching a category."""
    expenses = load_expenses()

    return [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]


def delete_expense(expense_id: int) -> bool:
    """Delete an expense by ID."""
    expenses = load_expenses()

    updated = [
        expense
        for expense in expenses
        if expense["id"] != expense_id
    ]

    if len(updated) == len(expenses):
        return False

    save_expenses(updated)
    return True


def calculate_total(category: str | None = None) -> float:
    """Calculate total expenses."""
    expenses = load_expenses()

    if category:
        expenses = [
            expense
            for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    return sum(expense["amount"] for expense in expenses)