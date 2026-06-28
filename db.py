import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "expenses.db"


def get_connection() -> sqlite3.Connection:
    """
    Return a connection to the SQLite database.
    Creates the data/ folder and database file if they don't exist yet.
    """
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # access columns by name, e.g. row["amount"]
    return conn


def init_db() -> None:
    """
    Create the expenses table if it doesn't already exist.
    Safe to call every time the app starts — no-op if table is already there.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            date TEXT NOT NULL DEFAULT (date('now'))
        )
    """)

    # Index speeds up the monthly/category analytics queries we'll add later
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_expenses_date
        ON expenses (date)
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    # Running this file directly initializes the database — useful for first-time setup
    init_db()
    print(f"Database initialized at: {DB_PATH}")