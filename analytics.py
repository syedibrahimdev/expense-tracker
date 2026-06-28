from datetime import date as date_module
from collections import defaultdict
from db import get_connection


def get_monthly_total(year: int = None, month: int = None) -> float:
    """
    Return total spending for a given year/month.
    Defaults to the current year/month if not specified.
    """
    today = date_module.today()
    year = year or today.year
    month = month or today.month

    month_prefix = f"{year:04d}-{month:02d}"

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT SUM(amount) as total FROM expenses WHERE date LIKE ?",
        (f"{month_prefix}%",),
    )
    row = cursor.fetchone()
    conn.close()
    return row["total"] or 0.0


def get_category_breakdown(year: int = None, month: int = None) -> dict:
    """
    Return {category: total_amount} for a given year/month, sorted by amount descending.
    Defaults to current year/month.
    """
    today = date_module.today()
    year = year or today.year
    month = month or today.month
    month_prefix = f"{year:04d}-{month:02d}"

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT category, SUM(amount) as total
        FROM expenses
        WHERE date LIKE ?
        GROUP BY category
        ORDER BY total DESC
        """,
        (f"{month_prefix}%",),
    )
    rows = cursor.fetchall()
    conn.close()
    return {row["category"]: row["total"] for row in rows}


def get_monthly_trend(num_months: int = 6) -> dict:
    """
    Return {'YYYY-MM': total_amount} for the last `num_months` months
    that actually have expense data, ordered chronologically.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT strftime('%Y-%m', date) as month, SUM(amount) as total
        FROM expenses
        GROUP BY month
        ORDER BY month DESC
        LIMIT ?
        """,
        (num_months,),
    )
    rows = cursor.fetchall()
    conn.close()

    trend = {row["month"]: row["total"] for row in rows}
    # Reverse so it's chronological (oldest -> newest) for charting later
    return dict(reversed(list(trend.items())))


def get_top_categories_all_time(limit: int = 5) -> dict:
    """Return the top N categories by total spending, across all time."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT category, SUM(amount) as total
        FROM expenses
        GROUP BY category
        ORDER BY total DESC
        LIMIT ?
        """,
        (limit,),
    )
    rows = cursor.fetchall()
    conn.close()
    return {row["category"]: row["total"] for row in rows}


def print_monthly_summary(year: int = None, month: int = None) -> None:
    """Print a readable monthly summary to the console — used by the CLI."""
    today = date_module.today()
    year = year or today.year
    month = month or today.month

    total = get_monthly_total(year, month)
    breakdown = get_category_breakdown(year, month)

    print(f"\n--- Monthly Insights: {year}-{month:02d} ---")
    if total == 0:
        print("No expenses recorded for this month.")
        return

    print(f"Total Spending: {total:.2f}\n")
    print("By Category:")
    for category, amount in breakdown.items():
        percentage = (amount / total) * 100
        bar = "█" * int(percentage // 5)
        print(f"  {category:<15}{amount:>10.2f}  ({percentage:5.1f}%)  {bar}")

    trend = get_monthly_trend(num_months=6)
    if len(trend) > 1:
        print("\nLast 6 Months Trend:")
        for m, amt in trend.items():
            print(f"  {m}: {amt:.2f}")


if __name__ == "__main__":
    print_monthly_summary()