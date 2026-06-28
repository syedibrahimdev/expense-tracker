from datetime import date as date_module
from db import get_connection


def add_expense(amount: float, category: str, description: str = "", expense_date: str = None) -> int:
    """
    Insert a new expense. If expense_date is None, defaults to today.
    Returns the new expense's id.
    """
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    if not category or not category.strip():
        raise ValueError("Category cannot be empty.")

    if expense_date is None:
        expense_date = date_module.today().isoformat()

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO expenses (amount, category, description, date)
        VALUES (?, ?, ?, ?)
        """,
        (amount, category.strip(), description.strip(), expense_date),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id


def get_all_expenses() -> list[dict]:
    """Return all expenses, most recent first."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC, id DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_expense_by_id(expense_id: int) -> dict | None:
    """Return a single expense by id, or None if not found."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def update_expense(expense_id: int, amount: float = None, category: str = None,
                    description: str = None, expense_date: str = None) -> bool:
    """
    Update one or more fields of an existing expense.
    Only provided (non-None) fields are changed.
    Returns True if a row was updated, False if no expense with that id exists.
    """
    existing = get_expense_by_id(expense_id)
    if existing is None:
        return False

    updated = {
        "amount": amount if amount is not None else existing["amount"],
        "category": category if category is not None else existing["category"],
        "description": description if description is not None else existing["description"],
        "date": expense_date if expense_date is not None else existing["date"],
    }

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE expenses
        SET amount = ?, category = ?, description = ?, date = ?
        WHERE id = ?
        """,
        (updated["amount"], updated["category"], updated["description"], updated["date"], expense_id),
    )
    conn.commit()
    conn.close()
    return True


def delete_expense(expense_id: int) -> bool:
    """
    Delete an expense by id.
    Returns True if a row was deleted, False if no expense with that id exists.
    """
    if get_expense_by_id(expense_id) is None:
        return False

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()
    return True


if __name__ == "__main__":
    # Quick manual smoke test
    from db import init_db
    init_db()

    new_id = add_expense(450.0, "Food", "Lunch with friends")
    print(f"Added expense #{new_id}")

    print("All expenses:", get_all_expenses())

    update_expense(new_id, amount=500.0)
    print("After update:", get_expense_by_id(new_id))

    deleted = delete_expense(new_id)
    print(f"Deleted: {deleted}")