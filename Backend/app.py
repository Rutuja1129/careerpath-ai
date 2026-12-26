"""He file kay karta: fakt server start karto.
CareerPath AI backend (Flask + SQLite).

Run:  pip install -r requirements.txt  then  python app.py

Baki sagla kam veglya files madhe ahe:
  database.py          - database tables
  auth.py              - password hash + login token
  careers.py           - career data + scoring logic (Python)
  ai_engine.py         - Google Gemini AI call
  learning_data.py     - 30 days plan: topics + test questions
  mentor.py            - AI Mentor chat logic (Gemini + local)
  routes_*.py          - API endpoints (frontend ikde connect hoto)
  helpers.py           - lahan common functions
"""
import os

from flask import Flask
from flask_cors import CORS

from database import init_db
from helpers import error
from routes_assessment import bp as assessment_bp
from routes_auth import bp as auth_bp
from routes_basic import bp as basic_bp
from routes_career import bp as career_bp
from routes_learning import bp as learning_bp
from routes_mentor import bp as mentor_bp
from routes_profile import bp as profile_bp
from routes_progress import bp as progress_bp

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024  # 1 MB request limit

# Frontend la backend sobat bolaychi permission (CORS).
# Local: localhost:5173. Live: FRONTEND_URL madhe Vercel cha URL takaycha.
# CORS_ORIGINS madhe comma ne ajun origins deta yetat.
_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:5174",
    "http://127.0.0.1:5174",
]
_frontend_url = os.environ.get("FRONTEND_URL", "").strip().rstrip("/")
if _frontend_url:
    _origins.append(_frontend_url)
_origins += [o.strip().rstrip("/") for o in os.environ.get("CORS_ORIGINS", "").split(",") if o.strip()]
CORS(app, resources={r"/api/*": {"origins": _origins}})

# Saglya route files app madhe jodto.
for blueprint in (basic_bp, auth_bp, profile_bp, career_bp, assessment_bp, progress_bp, learning_bp, mentor_bp):
    app.register_blueprint(blueprint)


# Chukicha URL aala tar spashta error message.
@app.errorhandler(404)
def not_found(_e):
    return error("Page or API route not found.", 404)


@app.errorhandler(405)
def method_not_allowed(_e):
    return error("This method is not allowed for this route.", 405)


@app.errorhandler(413)
def too_large(_e):
    return error("Request is too large.", 413)


@app.errorhandler(500)
def server_error(_e):
    return error("Something went wrong on the server.", 500)


init_db()  # Tables nastil tar banavto.

if __name__ == "__main__":
    app.run(
        host=os.environ.get("HOST", "0.0.0.0"),
        port=int(os.environ.get("PORT", "5000")),
        debug=os.environ.get("FLASK_DEBUG", "").lower() in ("1", "true", "yes"),
    )
