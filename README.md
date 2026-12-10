# Student Expense Tracker

A simple personal money diary for students, built with **Python Flask** and **SQLite** using **IBM Bob** as an AI coding partner.

**Built by:** Dwip Singh
**Program:** IBM SkillsBuild – Build Faster with IBM Bob: AI Coding Assistant (Hands-On Project)

---

## The Problem

Students often don't know where their pocket money goes. This app lets them record each expense and instantly see how much they have spent overall, per category and per month, all running locally on their own computer with no login, no cloud database and no API keys.

## Features

- Add an expense with amount, category, date and an optional note
- Fixed category dropdown: Food, Transport, Books, Entertainment, Shopping, Other
- Single-page dashboard showing all expenses in a table, newest first
- Filter expenses by category (the table updates as soon as you pick a category)
- Delete an expense, with a confirmation prompt
- Success and delete confirmation banners
- Three summary views:
  - **Total spending** (respects the active category filter)
  - **Spending by category** (always shows all six categories, including those with $0.00)
  - **This month's total** (current calendar month)
- Input validation: amounts must be positive numbers, the category must be one of the fixed options, and a date is required (checked in the browser and again on the server)
- Colorful, responsive card-style UI built with plain CSS

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask |
| Database | SQLite (local file `expenses.db`, created automatically on first run) |
| Frontend | HTML (Jinja2 templates), CSS, and two tiny inline JavaScript snippets (auto-submit filter, delete confirmation) |
| AI assistant | IBM Bob (Ask, Plan and Agent modes) |

## How I Used IBM Bob

I used Bob's three modes in sequence, with a structured prompt (Role, Task, Context, Constraints) in each.

### 1. Ask mode: understand the project

**Prompt**

```
Role: You are a friendly Python tutor.
Task: Explain how to build a Student Expense Tracker using Flask and SQLite.
Context: Students add expenses with amount, category, date and note, and see totals by category.
Constraints: Keep the explanation short, beginner-friendly, and free of external APIs.
```

**What Bob produced:** a beginner-friendly walkthrough covering the project structure, how to set up the SQLite table, how to build the Flask routes, the HTML templates, and how to run the app. It also included a data-flow diagram (form → POST → INSERT into SQLite → redirect, and Summary → GET → SELECT with SUM → totals table) and a table of key concepts: GET vs POST, SQL `INSERT`, `GROUP BY` with `SUM`, Jinja2 loops and `redirect()`.

### 2. Plan mode: plan the build

**Prompt**

```
Role: You are a beginner project planner.
Task: Make a simple step-by-step plan for a Student Expense Tracker.
Context: Use Python Flask, SQLite and a clean browser UI. Include add, view, filter and delete expenses, plus a monthly total.
Constraints: Run on localhost, use a local database, no login, no API keys, no complex libraries.
```

Bob asked three clarifying questions, and I answered them:

1. **Categories:** a fixed dropdown (Food, Transport, Books, Entertainment, Shopping, Other)
2. **Landing page:** a single dashboard at `/` with the add form, the expenses table with a category filter, and the totals
3. **Styling:** a modern, colorful look with cards and a clean table, using plain HTML/CSS only

Bob then produced a full plan, saved in this repo as [`expense-tracker-plan.md`](expense-tracker-plan.md). It splits the work into five sub-tasks, each with an intent, expected outcomes and a to-do list:

1. Project scaffold, database setup and CSS design system
2. Add Expense form and `POST /add`
3. Expense table with category filter
4. Delete expense
5. Totals cards (overall, per-category and monthly)

### 3. Agent mode: build the app

**Prompt**

```
Role: You are a Python developer helping a beginner.
Task: Build the complete Student Expense Tracker from the plan.
Context: Create a Flask web app with SQLite storage and a neat, colorful UI. Allow adding, viewing, filtering by category, and deleting expenses. Show total spending and category totals. Add a few sample categories.
Constraints: No external APIs, no API keys, no cloud database. Keep code simple, validate positive amounts, and provide exact localhost run steps.
```

Bob built the app by following the five sub-tasks from the plan:

- `database.py`: all SQLite code (`init_db`, `add_expense`, `get_expenses`, `delete_expense`, `get_total`, `get_category_totals`, `get_monthly_total`), using parameterized queries (`?`) to prevent SQL injection
- `app.py`: three routes (`GET /`, `POST /add`, `POST /delete/<id>`) using the POST-Redirect-GET pattern so refreshing the page doesn't resubmit a form
- `templates/base.html` and `templates/index.html`: the page layout and dashboard
- `static/style.css`: the colorful design system using CSS variables

## Project Structure

```
expense-tracker/
├── app.py                    # Flask routes: GET /, POST /add, POST /delete/<id>
├── database.py               # SQLite helpers (create table, add, list, delete, totals)
├── requirements.txt          # flask
├── expense-tracker-plan.md   # Bob's Plan mode output
├── README.md
├── templates/
│   ├── base.html             # Page shell (header, footer, CSS link)
│   └── index.html            # Dashboard: form, table, filter, totals
├── static/
│   └── style.css             # Styling
├── screenshots/              # Project screenshots
└── expenses.db               # SQLite database (auto-created on first run, not committed)
```

## How to Run

1. Install Python 3 from https://www.python.org/downloads/ (tick "Add python.exe to PATH" during install).
2. Open a terminal in the project folder:
   ```
   cd expense-tracker
   ```
3. Install Flask:
   ```
   pip install -r requirements.txt
   ```
4. Start the app:
   ```
   python app.py
   ```
5. Open **http://127.0.0.1:5000** in your browser.

The database file `expenses.db` is created automatically the first time the app starts.

> On Windows, if `python` isn't recognized, try `py app.py`, or call your Python installation directly (for example `& "C:\Users\<you>\anaconda3\python.exe" app.py`).

## Screenshots

### Ask mode

![Ask mode: prompt and project structure](screenshots/01-ask-mode.png)
![Ask mode: database setup](screenshots/01b-ask-mode-database.png)
![Ask mode: Flask app](screenshots/01c-ask-mode-flask-app.png)
![Ask mode: templates and running the app](screenshots/01d-ask-mode-templates.png)
![Ask mode: data flow and key concepts](screenshots/01e-ask-mode-data-flow.png)

### Plan mode

![Plan mode: updated plan summary](screenshots/02-plan-mode.png)

### Agent mode

![Agent mode](screenshots/03-agent-mode.png)

### The finished app

![Dashboard](screenshots/04-dashboard.png)
![Category filter](screenshots/05-filter.png)
![Totals](screenshots/06-totals.png)

## Challenges and What I Learned

**1. Bob login: "Account Not Ready Yet".** After installing Bob, my login showed that I had a valid IBMid but no subscription. I fixed it by activating the free Bob trial from the signup page with the same account, then logging in again.

**2. "Python was not found" error.** Running `python app.py` in Bob's terminal failed even though Python was installed on my PC. Using `where.exe python`, I found that the first result was the Microsoft Store shortcut in `WindowsApps`, which was hiding my real Python installs (Anaconda and a standalone install). I fixed it by running the app with the full path to the working Python interpreter. The permanent fix is to turn off the `python.exe` and `python3.exe` entries under *Settings → Apps → Advanced app settings → App execution aliases*.

**3. Using prompts effectively.** Structuring each prompt as Role, Task, Context and Constraints gave much better results from Bob. Answering Plan mode's clarifying questions before building meant Agent mode produced code that matched what I wanted.

**What I learned:** how Flask handles GET vs POST requests, how to store and query data with SQLite (`INSERT`, `GROUP BY`, `SUM`), how Jinja2 templates render data, why the POST-Redirect-GET pattern prevents duplicate submissions, and how to use AI modes (Ask, Plan, Agent) in order, from understanding, to planning, to building.

## Future Improvements

- Add a chart of spending by category
- Add date-range filters and an edit option for existing expenses
- Export expenses to CSV

## Acknowledgements

Built as part of the IBM SkillsBuild hands-on project with SkillUp, using IBM Bob.
