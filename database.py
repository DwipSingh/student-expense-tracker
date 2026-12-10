import sqlite3

DB_PATH = "expenses.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            amount   REAL    NOT NULL,
            category TEXT    NOT NULL,
            date     TEXT    NOT NULL,
            note     TEXT    DEFAULT ''
        )
    """)
    conn.commit()
    conn.close()


def add_expense(amount, category, date, note):
    conn = get_connection()
    conn.execute(
        "INSERT INTO expenses (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (amount, category, date, note),
    )
    conn.commit()
    conn.close()


def get_expenses(category=None):
    conn = get_connection()
    if category:
        rows = conn.execute(
            "SELECT * FROM expenses WHERE category = ? ORDER BY date DESC",
            (category,),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM expenses ORDER BY date DESC"
        ).fetchall()
    conn.close()
    return rows


def delete_expense(expense_id):
    conn = get_connection()
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()


def get_total(category=None):
    conn = get_connection()
    if category:
        row = conn.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE category = ?",
            (category,),
        ).fetchone()
    else:
        row = conn.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM expenses"
        ).fetchone()
    conn.close()
    return row[0]


def get_category_totals():
    conn = get_connection()
    rows = conn.execute(
        "SELECT category, COALESCE(SUM(amount), 0) AS total "
        "FROM expenses GROUP BY category"
    ).fetchall()
    conn.close()
    return {row["category"]: row["total"] for row in rows}


def get_monthly_total(year_month):
    conn = get_connection()
    row = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE date LIKE ?",
        (year_month + "%",),
    ).fetchone()
    conn.close()
    return row[0]
