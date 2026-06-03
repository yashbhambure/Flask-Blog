# FLASK BLOG POST WEB APPLICATION

Minimal Flask blog scaffold with authentication, posts, and comments.

Setup (Windows PowerShell):

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
setx FLASK_APP "run.py"
flask db init
flask db migrate -m "initial"
flask db upgrade
flask run
```

Notes:
- Create a `.env` or set `SECRET_KEY` and `DATABASE_URL` for production.
