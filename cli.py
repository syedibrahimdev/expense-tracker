from crud import add_expense, get_all_expenses, get_expense_by_id, update_expense, delete_expense

CATEGORIES = ["Food", "Transport", "Bills", "Shopping", "Entertainment", "Health", "Other"]


def print_menu() -> None:
    print("\n" + "=" * 40)
    print("SMART EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Monthly Insights")
    print("6. Export Monthly PDF Report")
    print("7. Exit")
    print("=" * 40)


def prompt_category() -> str:
    print("\nCategories:")
    for i, cat in enumerate(CATEGORIES, start=1):
        print(f"  {i}. {cat}")
    choice = input("Choose category number (or type a custom one): ").strip()

    if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
        return CATEGORIES[int(choice) - 1]
    return choice if choice else "Other"


def handle_add_expense() -> None:
    print("\n--- Add New Expense ---")
    try:
        amount = float(input("Amount: ").strip())
    except ValueError:
        print("Invalid amount. Must be a number.")
        return

    category = prompt_category()
    description = input("Description (optional): ").strip()
    date_input = input("Date (YYYY-MM-DD, leave blank for today): ").strip()
    expense_date = date_input if date_input else None

    try:
        new_id = add_expense(amount, category, description, expense_date)
        print(f"Expense added with ID #{new_id}")
    except ValueError as e:
        print(f"{e}")


def handle_view_expenses() -> None:
    print("\n--- All Expenses ---")
    expenses = get_all_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'ID':<5}{'Date':<12}{'Category':<15}{'Amount':<10}{'Description'}")
    print("-" * 60)
    for e in expenses:
        print(f"{e['id']:<5}{e['date']:<12}{e['category']:<15}{e['amount']:<10.2f}{e['description'] or ''}")

    total = sum(e["amount"] for e in expenses)
    print("-" * 60)
    print(f"Total: {total:.2f}  ({len(expenses)} expenses)")


def handle_update_expense() -> None:
    print("\n--- Update Expense ---")
    try:
        expense_id = int(input("Enter Expense ID to update: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    existing = get_expense_by_id(expense_id)
    if not existing:
        print(f"No expense found with ID #{expense_id}")
        return

    print(f"Current: {existing}")
    print("Leave a field blank to keep its current value.")

    amount_input = input(f"New amount [{existing['amount']}]: ").strip()
    category_input = input(f"New category [{existing['category']}]: ").strip()
    description_input = input(f"New description [{existing['description']}]: ").strip()
    date_input = input(f"New date [{existing['date']}]: ").strip()

    try:
        amount = float(amount_input) if amount_input else None
    except ValueError:
        print("Invalid amount, keeping original value.")
        amount = None

    updated = update_expense(
        expense_id,
        amount=amount,
        category=category_input or None,
        description=description_input or None,
        expense_date=date_input or None,
    )
    print("Expense updated." if updated else "Update failed.")


def handle_delete_expense() -> None:
    print("\n--- Delete Expense ---")
    try:
        expense_id = int(input("Enter Expense ID to delete: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    confirm = input(f"Are you sure you want to delete expense #{expense_id}? (y/n): ").strip().lower()
    if confirm != "y":
        print("Cancelled.")
        return

    deleted = delete_expense(expense_id)
    print("Expense deleted." if deleted else f"No expense found with ID #{expense_id}")


def handle_monthly_insights() -> None:
    from analytics import print_monthly_summary
    print_monthly_summary()


def handle_export_pdf() -> None:
    from report import generate_monthly_report
    path = generate_monthly_report()
    print(f"Report exported to: {path}")


def run() -> None:
    from db import init_db
    init_db()

    actions = {
        "1": handle_add_expense,
        "2": handle_view_expenses,
        "3": handle_update_expense,
        "4": handle_delete_expense,
        "5": handle_monthly_insights,
        "6": handle_export_pdf,
    }

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "7":
            print("Goodbye!")
            break

        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    run()