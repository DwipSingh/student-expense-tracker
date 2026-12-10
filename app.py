import datetime
from flask import Flask, render_template, request, redirect, url_for
from database import (
    init_db,
    add_expense,
    get_expenses,
    delete_expense,
    get_total,
    get_category_totals,
    get_monthly_total,
)

app = Flask(__name__)
init_db()

CATEGORIES = ["Food", "Transport", "Books", "Entertainment", "Shopping", "Other"]


@app.route("/")
def index():
    category = request.args.get("category", "")
    saved = request.args.get("saved", "")
    deleted = request.args.get("deleted", "")

    expenses = get_expenses(category if category else None)
    total = get_total(category if category else None)
    category_totals_raw = get_category_totals()
    # Build a full list from fixed categories so every category always appears
    category_totals = [
        (cat, category_totals_raw.get(cat, 0.0)) for cat in CATEGORIES
    ]
    year_month = datetime.date.today().strftime("%Y-%m")
    monthly_total = get_monthly_total(year_month)
    month_label = datetime.date.today().strftime("%B %Y")

    return render_template(
        "index.html",
        expenses=expenses,
        categories=CATEGORIES,
        selected_category=category,
        total=total,
        category_totals=category_totals,
        monthly_total=monthly_total,
        month_label=month_label,
        saved=saved,
        deleted=deleted,
    )


@app.route("/add", methods=["POST"])
def add():
    amount_str = request.form.get("amount", "").strip()
    category = request.form.get("category", "").strip()
    date = request.form.get("date", "").strip()
    note = request.form.get("note", "").strip()

    try:
        amount = float(amount_str)
        if amount <= 0:
            raise ValueError("Amount must be positive")
    except ValueError:
        return redirect(url_for("index", error="invalid_amount"))

    if category not in CATEGORIES:
        return redirect(url_for("index", error="invalid_category"))

    if not date:
        return redirect(url_for("index", error="missing_date"))

    add_expense(amount, category, date, note)
    return redirect(url_for("index", saved="1"))


@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete(expense_id):
    category = request.form.get("category", "")
    delete_expense(expense_id)
    params = {"deleted": "1"}
    if category:
        params["category"] = category
    return redirect(url_for("index", **params))


if __name__ == "__main__":
    app.run(debug=True)
