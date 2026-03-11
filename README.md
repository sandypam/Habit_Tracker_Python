# HabitFlow

A clean, modern habit tracker built with **Flask**, **SQLite**, **Alpine.js**, and **Tailwind CSS**.

HabitFlow lets users create an account, track daily habits, visualize consistency with a GitHub-style heatmap, and review progress through streaks, completion metrics, and charts.

## Why I built it

This project was designed as a production-style portfolio app that shows how to structure a real Flask application with:

- authenticated user accounts
- clean blueprint-based organization
- reusable templates and static assets
- SQLite persistence with SQLAlchemy models
- responsive UI with modern styling
- interactive dashboard behavior without a heavy frontend framework

## Features

### Core habit tracking
- User registration and login
- Secure password hashing and session-based authentication
- Create habits with:
  - name
  - description
  - optional category
  - color label
- Daily habit check-ins
- Archive and restore habits without losing history
- Drag-and-drop habit ordering

### Dashboard experience
- Today view with quick check-off actions
- Daily completion progress bar
- Weekly overview chart
- Mobile-friendly responsive layout
- Dark mode toggle

### Progress and analytics
- GitHub-style heatmap for consistency over time
- Current streak
- Longest streak
- 30-day completion percentage
- Stats page with:
  - trend charts
  - best-performing habits
  - weekly summaries
  - monthly summaries

### Reminder configuration
- Daily reminders
- Specific weekday reminders
- Every X days reminders
- Reminder time selection

## Tech stack

- **Backend:** Flask, Flask-Login, Flask-SQLAlchemy
- **Database:** SQLite
- **Frontend:** Jinja templates, Alpine.js, Tailwind CSS
- **Charts:** Chart.js
- **Auth:** Werkzeug password hashing + Flask session management

## Project structure

```text
habit_tracker_app/
├── app/
│   ├── auth/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── habits/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── main/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── stats/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   ├── templates/
│   │   ├── auth/
│   │   ├── habits/
│   │   ├── main/
│   │   ├── stats/
│   │   └── base.html
│   ├── __init__.py
│   ├── extensions.py
│   └── models.py
├── docs/
│   └── SCREENSHOTS.md
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── run.py
```

## Getting started

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd habit_tracker_app
```

### 2. Create a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set environment variables

Copy `.env.example` to `.env` and update values as needed.

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

Example `.env` values:

```env
SECRET_KEY=change-me
DATABASE_URL=sqlite:///habits.db
```

### 5. Run the app

```bash
python run.py
```

Then open:

`http://127.0.0.1:5000`

## Demo checklist for GitHub screenshots

Once the app is running, a good set of screenshots would be:

1. landing page
2. dashboard in light mode
3. dashboard in dark mode
4. habit detail page with heatmap
5. stats page
6. mobile responsive view

A placeholder guide is included in `docs/SCREENSHOTS.md`.

## GitHub repo tips

For a polished portfolio repo, consider adding:

- a few screenshots in `/docs`
- a short demo GIF
- seeded sample data for demo accounts
- tests for auth, habit creation, and check-in flows
- deployment notes for Render, Railway, or Fly.io

## Production-hardening ideas

This project is intentionally structured like a real application, but for a fuller production deployment I would still add:

- CSRF protection
- stronger server-side validation
- Alembic migrations
- rate limiting for auth endpoints
- background jobs for actual reminder delivery
- PostgreSQL support for hosted deployments
- automated test coverage
- error monitoring and logging

## License

This project is available under the MIT License.
