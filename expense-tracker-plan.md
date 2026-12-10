# Student Expense Tracker — Plan

## Top-Level Overview

Build a single-page Student Expense Tracker running on localhost with **Python Flask** and **SQLite**. The single `/` dashboard shows an Add Expense form, a filterable expense table, total spending, per-category totals, and a monthly total — all on one page. No login, no external APIs, no JavaScript libraries.

**Confirmed Design Decisions**
- Categories are a fixed dropdown: Food, Transport, Books, Entertainment, Shopping, Other
- `/` is the only page — a full dashboard (form + table + totals in one view)
- Styling: modern card layout, colorful accent, responsive, plain HTML/CSS only

---

## Sub-Tasks

---

### Sub-Task 1 — Project Scaffold & Database Setup

**Intent**
Create the project skeleton (folder layout, requirements, and SQLite schema) so every later sub-task has a stable foundation to build on.

**Expected Outcomes**
- Folder structure exists with `app.py`, `database.py`, `templates/`, `static/`, `requirements.txt`
- Running `python app.py` starts Flask without errors
- `expenses.db` is created automatically on first run with the correct `expenses` table

**Todo List**
1. Create `requirements.txt` listing `flask`
2. Create `database.py` with `init_db()` and `get_connection()` helpers
3. Create `app.py` with the Flask app, call `init_db()` on startup, and a placeholder `GET /` route
4. Create `templates/base.html` as the page shell (page title, CSS link, body wrapper)
5. Create `static/style.css` with the full design system: CSS variables for accent color, card styles, responsive grid, table styles, button styles, and form styles

**Relevant Context**
- SQLite is part of Python's standard library — no extra install needed
- `expenses` table columns: `id` INTEGER PK AUTOINCREMENT, `amount` REAL, `category` TEXT, `date` TEXT (YYYY-MM-DD), `note` TEXT
- Accent color: a bright, modern tone (e.g. `#4f46e5` indigo or `#0ea5e9` sky blue)
- Use CSS Grid for the dashboard layout (form card on the left, stats cards on the right)

**Status**: `[x] done`

---

### Sub-Task 2 — Add Expense Form

**Intent**
Let students record a new expense via a form at the top of the dashboard that POSTs to Flask and writes to SQLite, then reloads the same `/` dashboard.

**Expected Outcomes**
- The Add Expense form card renders at the top of `/` with fields: amount, category (fixed dropdown), date, note
- `POST /add` inserts the row and redirects back to `/` with a `?saved=1` flag
- A green success banner appears at the top of the page when `?saved=1` is present in the URL

**Todo List**
1. Add `POST /add` route to `app.py`; on success redirect to `/?saved=1`
2. Write `add_expense(amount, category, date, note)` in `database.py`
3. Create `templates/index.html` extending `base.html`; include the form card with the fixed category dropdown (Food, Transport, Books, Entertainment, Shopping, Other)
4. Show a dismissible success banner in `index.html` when `request.args.get('saved')` is `'1'`

**Relevant Context**
- Use `?` parameter binding in SQL to prevent injection
- Redirect after POST (POST-Redirect-GET) to prevent duplicate submissions on browser refresh
- The fixed category list: `["Food", "Transport", "Books", "Entertainment", "Shopping", "Other"]`

**Status**: `[x] done`

---

### Sub-Task 3 — Expense Table with Category Filter

**Intent**
Display all recorded expenses in a card below the form, with a category filter dropdown that narrows the table in place. Totals shown below are always scoped to the filtered view.

**Expected Outcomes**
- The expenses table card is part of `/` and shows: date, category, amount, note, delete button
- A category filter dropdown above the table submits as a GET param `?category=Food`
- Selecting "All" clears the filter and shows every expense
- Table rows are ordered by date descending
- An empty-state message shows when no expenses match the filter

**Todo List**
1. Extend the `GET /` route to read optional `category` query param
2. Write `get_expenses(category=None)` in `database.py` — returns all rows, or filtered by category
3. Add the expense table section to `templates/index.html` with the filter form above it
4. The category dropdown in the filter uses the same fixed list plus an "All" option at the top
5. Retain the selected category value in the filter dropdown after submit

**Relevant Context**
- Use `WHERE category = ?` when a category is selected; omit the WHERE clause otherwise
- The delete button column is added here but wired up in Sub-Task 4

**Status**: `[x] done`

---

### Sub-Task 4 — Delete Expense

**Intent**
Allow students to remove a specific expense by clicking a Delete button on its table row.

**Expected Outcomes**
- Clicking Delete on a row removes that expense from the database
- The page redirects back to `/` (preserving the active `?category=` filter)
- A red-tinted "Deleted" banner confirms the removal

**Todo List**
1. Add `POST /delete/<int:expense_id>` route to `app.py`
2. Write `delete_expense(expense_id)` in `database.py`
3. Wire each Delete button in `index.html` to a mini form posting to `/delete/<id>`; include a hidden field carrying the current `category` filter so the redirect preserves it
4. Show a "deleted" banner in `index.html` when `request.args.get('deleted')` is `'1'`

**Relevant Context**
- Use POST (not GET) for destructive actions
- Redirect URL: `/?category=<current>&deleted=1`

**Status**: `[x] done`

---

### Sub-Task 5 — Totals Cards

**Intent**
Show three summary cards below the expense table: total spending (all time, or filtered), per-category breakdown, and the current month's total — giving students an instant financial snapshot.

**Expected Outcomes**
- **Total Spending card**: sum of all expenses currently shown (respects the category filter)
- **Category Totals card**: list of each category and its sum across all data (always unfiltered for full picture)
- **Monthly Total card**: sum of expenses in the current calendar month (always unfiltered)
- All three cards update automatically whenever expenses are added or deleted

**Todo List**
1. Write `get_total(category=None)` in `database.py` — sums `amount`, optionally filtered by category
2. Write `get_category_totals()` in `database.py` — `GROUP BY category`, returns all categories with a spend
3. Write `get_monthly_total(year_month)` in `database.py` — sums `amount WHERE date LIKE 'YYYY-MM%'`
4. Pass all three results into the `GET /` route's template context
5. Add three stat cards to `templates/index.html` below the expense table using the card design from Sub-Task 1

**Relevant Context**
- Compute `year_month` in `app.py` using `datetime.date.today().strftime('%Y-%m')`
- Category Totals card should show `$0.00` for categories with no spend (iterate the fixed list, not just DB results)
- Use the same accent color for card headers to keep the UI cohesive

**Status**: `[x] done`

---

## File Map

```
expense-tracker/
├── app.py                  # Flask routes: GET /, POST /add, POST /delete/<id>
├── database.py             # DB helpers: init_db, get_connection, add_expense,
│                           #   get_expenses, delete_expense, get_total,
│                           #   get_category_totals, get_monthly_total
├── requirements.txt        # flask
├── expenses.db             # auto-created on first run
├── templates/
│   ├── base.html           # page shell (HTML boilerplate, CSS link, body wrapper)
│   └── index.html          # single dashboard: form + table + filter + totals cards
└── static/
    └── style.css           # full design system (variables, cards, table, form, buttons)
```

---

## Dashboard Layout

The single `/` page is divided into sections top-to-bottom:

```
┌──────────────────────────────────────────┐
│  🎓 Student Expense Tracker  (header)    │
├──────────────────────────────────────────┤
│  [Success / Deleted banner — conditional]│
├─────────────────────┬────────────────────┤
│  Add Expense Card   │  Quick Stats       │
│  (form)             │  (monthly total)   │
├─────────────────────┴────────────────────┤
│  Category Filter bar                     │
│  Expenses Table (date/cat/amt/note/del)  │
├──────────────────────────────────────────┤
│  Total Spending Card                     │
│  Category Totals Card                    │
└──────────────────────────────────────────┘
```

---

## Implementation Notes

- All routes live in `app.py`; all SQL helpers live in `database.py`
- Use `redirect(url_for('index', **params))` after every POST (POST-Redirect-GET pattern)
- Fixed category list is defined once in `app.py` as `CATEGORIES` and passed to every template that needs it
- No JavaScript required — all interactions are plain HTML form submissions
- `app.run(debug=True)` is sufficient for localhost development
- CSS uses custom properties (`--accent`, `--bg`, `--card-bg`, `--text`) so the color scheme can be changed in one place
