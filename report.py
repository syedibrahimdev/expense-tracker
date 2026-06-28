from datetime import date as date_module
from pathlib import Path
from fpdf import FPDF

from analytics import get_monthly_total, get_category_breakdown, get_monthly_trend
from charts import generate_all_charts

REPORTS_DIR = Path(__file__).parent / "reports"


class ExpenseReportPDF(FPDF):
    """Custom PDF class with a consistent header/footer for every page."""

    def header(self):
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(40, 40, 40)
        self.cell(0, 12, "Smart Expense Tracker - Monthly Report", align="C")
        self.ln(15)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

    def section_title(self, title: str):
        self.set_font("Helvetica", "B", 13)
        self.set_text_color(20, 20, 20)
        self.cell(0, 10, title)
        self.ln(8)

    def body_text(self, text: str):
        self.set_font("Helvetica", "", 11)
        self.set_text_color(60, 60, 60)
        self.multi_cell(0, 7, text)
        self.ln(2)


def generate_monthly_report(year: int = None, month: int = None) -> str:
    """
    Generate a PDF report for the given month (defaults to current month).
    Returns the path to the saved PDF file.
    """
    today = date_module.today()
    year = year or today.year
    month = month or today.month
    month_name = date_module(year, month, 1).strftime("%B %Y")

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    total = get_monthly_total(year, month)
    breakdown = get_category_breakdown(year, month)
    trend = get_monthly_trend(num_months=6)
    chart_paths = generate_all_charts(year, month)

    pdf = ExpenseReportPDF()
    pdf.add_page()

    # --- Summary section ---
    pdf.section_title(f"Summary - {month_name}")

    if total == 0:
        pdf.body_text("No expenses were recorded for this month.")
    else:
        pdf.body_text(f"Total Spending: {total:.2f}")
        pdf.body_text(f"Number of Categories: {len(breakdown)}")

        top_category = max(breakdown, key=breakdown.get)
        pdf.body_text(f"Top Spending Category: {top_category} ({breakdown[top_category]:.2f})")

    pdf.ln(5)

    # --- Category breakdown table ---
    if breakdown:
        pdf.section_title("Category Breakdown")
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(80, 8, "Category", border=1)
        pdf.cell(50, 8, "Amount", border=1)
        pdf.cell(40, 8, "% of Total", border=1)
        pdf.ln()

        pdf.set_font("Helvetica", "", 10)
        for category, amount in breakdown.items():
            percentage = (amount / total) * 100 if total else 0
            pdf.cell(80, 8, category, border=1)
            pdf.cell(50, 8, f"{amount:.2f}", border=1)
            pdf.cell(40, 8, f"{percentage:.1f}%", border=1)
            pdf.ln()
        pdf.ln(8)

    # --- Charts ---
    if chart_paths.get("pie"):
        pdf.section_title("Spending by Category (Pie Chart)")
        pdf.image(chart_paths["pie"], w=120, x=(210 - 120) / 2)  # centered on A4
        pdf.ln(5)

    if chart_paths.get("bar"):
        pdf.add_page()
        pdf.section_title("Spending by Category (Bar Chart)")
        pdf.image(chart_paths["bar"], w=170)
        pdf.ln(5)

    if chart_paths.get("trend") and len(trend) > 1:
        pdf.section_title("6-Month Spending Trend")
        pdf.image(chart_paths["trend"], w=170)
        pdf.ln(5)

    # --- Save ---
    filename = f"expense_report_{year}_{month:02d}.pdf"
    output_path = REPORTS_DIR / filename
    pdf.output(str(output_path))

    return str(output_path)


if __name__ == "__main__":
    path = generate_monthly_report()
    print(f"Report generated: {path}")