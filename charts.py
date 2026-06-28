from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # non-interactive backend — safe for script/CLI use, no display needed
import matplotlib.pyplot as plt

from analytics import get_category_breakdown, get_monthly_trend

CHARTS_DIR = Path(__file__).parent / "reports" / "charts"


def _ensure_charts_dir() -> None:
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)


def generate_category_pie_chart(year: int = None, month: int = None) -> str | None:
    """
    Generate a pie chart of spending by category for the given month.
    Returns the saved file path, or None if there's no data to chart.
    """
    breakdown = get_category_breakdown(year, month)
    if not breakdown:
        return None

    _ensure_charts_dir()

    labels = list(breakdown.keys())
    values = list(breakdown.values())

    plt.figure(figsize=(7, 7))
    plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        colors=plt.cm.Set3.colors,
    )
    plt.title("Spending by Category", fontsize=14, fontweight="bold")
    plt.tight_layout()

    output_path = CHARTS_DIR / "category_pie_chart.png"
    plt.savefig(output_path, dpi=150)
    plt.close()
    return str(output_path)


def generate_category_bar_chart(year: int = None, month: int = None) -> str | None:
    """
    Generate a horizontal bar chart of spending by category, sorted highest first.
    Returns the saved file path, or None if there's no data to chart.
    """
    breakdown = get_category_breakdown(year, month)
    if not breakdown:
        return None

    _ensure_charts_dir()

    categories = list(breakdown.keys())
    amounts = list(breakdown.values())

    plt.figure(figsize=(8, 5))
    bars = plt.barh(categories, amounts, color="#4C72B0")
    plt.gca().invert_yaxis()  # highest spend at the top
    plt.xlabel("Amount")
    plt.title("Spending by Category", fontsize=14, fontweight="bold")

    for bar, amount in zip(bars, amounts):
        plt.text(
            bar.get_width() + max(amounts) * 0.01,
            bar.get_y() + bar.get_height() / 2,
            f"{amount:.0f}",
            va="center",
            fontsize=9,
        )

    plt.tight_layout()
    output_path = CHARTS_DIR / "category_bar_chart.png"
    plt.savefig(output_path, dpi=150)
    plt.close()
    return str(output_path)


def generate_trend_line_chart(num_months: int = 6) -> str | None:
    """
    Generate a line chart of total spending over the last `num_months` months.
    Returns the saved file path, or None if there's no data to chart.
    """
    trend = get_monthly_trend(num_months)
    if not trend:
        return None

    _ensure_charts_dir()

    months = list(trend.keys())
    totals = list(trend.values())

    plt.figure(figsize=(8, 5))
    plt.plot(months, totals, marker="o", linewidth=2, color="#DD8452")
    plt.title(f"Spending Trend - Last {len(months)} Months", fontsize=14, fontweight="bold")
    plt.xlabel("Month")
    plt.ylabel("Total Spending")
    plt.grid(linestyle="--", alpha=0.5)
    plt.xticks(rotation=30)
    plt.tight_layout()

    output_path = CHARTS_DIR / "trend_line_chart.png"
    plt.savefig(output_path, dpi=150)
    plt.close()
    return str(output_path)


def generate_all_charts(year: int = None, month: int = None) -> dict:
    """
    Generate all three charts and return a dict of their file paths.
    Any chart with no data will have a value of None.
    """
    return {
        "pie": generate_category_pie_chart(year, month),
        "bar": generate_category_bar_chart(year, month),
        "trend": generate_trend_line_chart(),
    }


if __name__ == "__main__":
    paths = generate_all_charts()
    for name, path in paths.items():
        status = path if path else "No data — chart skipped"
        print(f"{name}: {status}")