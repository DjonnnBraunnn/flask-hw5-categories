# HW5 — Flask + SQLAlchemy + Flask-Migrate (Categories)

Minimal ready-to-run project that adds a **Category** model and `category_id` FK to **Question**.

---

## 🧭 Quick start (Windows / PyCharm terminal, **PowerShell + venv**)

### 0) Create and activate virtual environment (recommended)
```bash
python -m venv .venv
.venv\Scripts\activate
```
You should see `(.venv)` at the beginning of the prompt.

### 1) Install dependencies **into the venv**
```bash
py -m pip install Flask Flask-SQLAlchemy Flask-Migrate
```

### 2) Tell Flask where the app entry is
```bash
set FLASK_APP=run.py
```

### 3) Run migrations (**commands one by one**)
> If PowerShell can't find `flask`, use the `py -m flask ...` variant.

```bash
# Option A (if 'flask' is recognized)
flask db init
flask db migrate -m "Add Category and category_id to Question"
flask db upgrade

# Option B (always works)
py -m flask db init
py -m flask db migrate -m "Add Category and category_id to Question"
py -m flask db upgrade
```

### 4) Run the server
```bash
py run.py
```
Open:
```
http://127.0.0.1:5000/ping
```
Expected response:
```json
{"status": "ok"}
```

---

## 🧠 Notes
- A local SQLite database file **`app.db`** will be created automatically.
- Endpoint `/ping` is for quick health check.
- Works with PowerShell, Command Prompt, and PyCharm terminal.
- If you already use a global environment, you may skip step 0.
