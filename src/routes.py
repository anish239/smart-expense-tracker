from fastapi import APIRouter, HTTPException, Query

from src.models import Expense, ExpenseCreate, ExpenseSummary
from src.storage import (
    add_expense,
    calculate_total,
    delete_expense,
    get_all_expenses,
    get_expenses_by_category,
)

router = APIRouter(prefix="", tags=["Expenses"])


@router.get("/health", summary="Health Check")
def health_check():
    """Check whether the API is running."""
    return {"status": "API is running"}


@router.post(
    "/expenses",
    response_model=Expense,
    status_code=201,
    summary="Add a new expense",
)
def create_expense(expense: ExpenseCreate):
    """Create and store a new expense."""
    return add_expense(expense.model_dump(mode="json"))


@router.get(
    "/expenses",
    response_model=list[Expense],
    summary="Get all expenses",
)
def list_expenses(category: str | None = Query(default=None)):
    """Retrieve all expenses or filter them by category."""
    if category:
        return get_expenses_by_category(category)

    return get_all_expenses()


@router.get(
    "/expenses/summary",
    response_model=ExpenseSummary,
    summary="Calculate total expenses",
)
def expense_summary(category: str | None = Query(default=None)):
    """Calculate total expenses overall or by category."""
    return ExpenseSummary(total=calculate_total(category))


@router.delete(
    "/expenses/{expense_id}",
    summary="Delete an expense",
)
def remove_expense(expense_id: int):
    """Delete an expense using its ID."""
    if not delete_expense(expense_id):
        raise HTTPException(
            status_code=404,
            detail="Expense not found",
        )

    return {"message": "Expense deleted successfully"}