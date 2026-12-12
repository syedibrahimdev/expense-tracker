<div align="center">

# 💰 Smart Expense Tracker

**A CLI-based expense tracker with SQLite storage, spending analytics, and automated monthly PDF report generation — complete with charts.**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white)](https://matplotlib.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

[📂 Source Code](https://github.com/syedibrahimdev/expense-tracker) · [🐛 Report Bug](https://github.com/syedibrahimdev/expense-tracker/issues)

</div>

---

## 🧐 What Is This?

Everyone tracks expenses for about three days before giving up — usually because the tools are either too simple (a plain spreadsheet with no insights) or too complex (a full budgeting app you don't need). This project is a lightweight CLI tool that handles the whole loop: **log an expense → see where your money goes → get a polished PDF report you can actually save or share** — all backed by a real SQLite database, not a flat file.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| ➕ Add / View / Update / Delete | Full CRUD on expenses via a simple menu-driven CLI |
| 🗄️ SQLite Storage | Persistent, structured storage — not a CSV that breaks on a stray comma |
| 📊 Monthly Insights | Category breakdown, percentages, and ASCII bar chart right in the terminal |
| 📈 Spending Trends | Totals for the last 6 months that have data |
| 🖼️ Chart Generation | Pie chart, bar chart, and trend line chart via Matplotlib |
| 📄 PDF Report Export | One-command export of a full monthly report with summary, table, and charts |

---

## 🖼️ Preview

**CLI Menu**

![CLI Menu](images/cli_menu.png)

**Sample PDF Report**

![PDF Report Preview - Page 1](images/report_preview1.png)
![PDF Report Preview - Page 2](images/report_preview2.png)

---

## 🏗️ Architecture

**Flow:**

```
User Input (CLI)
        |
     cli.py        menu loop, input handling
     |      |
     |      +--> analytics.py --> charts.py --> report.py
     |            (SQL aggregation)  (Matplotlib)  (PDF via FPDF2)
     v                  |
  crud.py               |
 (add/view/update/      |
  delete)               |
     |                  |
     +------> db.py <---+
              (SQLite connection + schema)
```

`analytics.py` queries the database directly; it does not go through `crud.py`.

---

## 📁 Project Structure
expense-tracker/

│

├── main.py              # Entry point — run this to launch the CLI

├── cli.py                # Menu-driven interface, input handling

├── crud.py                # Add/view/update/delete expense functions

├── db.py                   # SQLite connection + schema setup

├── analytics.py             # Monthly totals, category breakdown, trends (SQL aggregation)

├── charts.py                 # Matplotlib chart generation (pie, bar, trend line)

├── report.py                  # PDF report builder (FPDF2)

│

├── data/

│   └── expenses.db             # SQLite database (auto-created on first run, not tracked in git)

│

├── reports/

│   ├── charts/                  # Generated chart PNGs (not tracked in git)

│   └── expense_report_*.pdf      # Generated monthly reports (not tracked in git)

│

├── requirements.txt

├── .gitignore

└── README.md

---

## 🚀 Getting Started

```bash
# 1. Clone the repo
git clone https://github.com/syedibrahimdev/expense-tracker.git
cd expense-tracker

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python main.py
```

The database is created automatically on first run — no manual setup needed.

---

## 🖥️ How to Use
========================================

SMART EXPENSE TRACKER

1. Add Expense
2. View All Expenses
3. Update Expense
4. Delete Expense
5. Monthly Insights
6. Export Monthly PDF Report
7. Exit

========================================

- **Add Expense** — enter amount, pick a category (or type your own), optional description and date
- **View All Expenses** — see a full table with running total
- **Monthly Insights** — terminal-based breakdown with percentages and a quick ASCII bar chart
- **Export Monthly PDF Report** — generates a full report in `reports/` with summary, category table, and 3 charts

---

## 🔧 Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3.10+ |
| Database | SQLite (`sqlite3` stdlib) |
| Charts | Matplotlib |
| PDF Generation | FPDF2 |

---

## ⚠️ Known Limitations

This is a learning project. These are the issues I know about:

- **Input validation is incomplete.** Dates are not validated (`2026-13-45` is stored), so rows with malformed dates are left out of monthly totals. `nan` as an amount crashes the CLI, and `inf` is accepted. Updating an expense skips the checks that adding one has, so an amount can be changed to a negative number.
- **Category names are case-sensitive**, so `Food` and `food` are reported as separate categories.
- **Monthly queries use `LIKE` on the date column, which scans the whole table** instead of using the date index. This is fine for personal-scale data.
- **Insights and PDF export always use the current month**, and the trend shows the latest months that have data, not a calendar window.
- **PDF export fails on non-Latin category names** (for example Urdu), because it uses the built-in Helvetica font.
- **There are no automated tests.**

---

## 🗺️ Roadmap

- [x] Full CRUD via CLI
- [x] SQLite storage
- [x] Monthly analytics and category breakdown
- [x] Chart generation (pie, bar, trend)
- [x] PDF report export
- [ ] Budget limits with overspend warnings
- [ ] Recurring expense support (e.g. monthly rent auto-logged)
- [ ] Export to CSV/Excel
- [ ] Web dashboard version (Streamlit)

---

## 🤝 Contributing

Pull requests are welcome. For major changes, open an issue first to discuss what you'd like to change.

---

## 👨‍💻 Author

**Syed Ibrahim Ahmed**
[![GitHub](https://img.shields.io/badge/GitHub-syedibrahimdev-181717?style=flat&logo=github)](https://github.com/syedibrahimdev)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=flat&logo=linkedin)](https://linkedin.com/in/syed-ibrahim-ahmed)

---

<div align="center">
  <sub>Built because spreadsheets are where good financial habits go to die</sub>
</div>
