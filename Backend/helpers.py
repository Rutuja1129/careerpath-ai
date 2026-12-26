"""He file kay karta: lahan common helpers.
Small helper functions used by many files: time, error reply,
reading JSON, and cleaning user input.
"""
import re
from datetime import datetime, timezone

from flask import jsonify, request

# Simple email format check, used by signup and login.
EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


# Current time in ISO format, saved with users and assessments.
def now_iso():
    return datetime.now(timezone.utc).isoformat()


# Same error shape for every API, so frontend can show the message.
def error(message, status=400):
    return jsonify({"success": False, "message": message}), status


# Read JSON body safely. Wrong/empty body becomes empty dict.
def json_body():
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}


# Make any value clean short text.
def clean_text(value, limit=200):
    return str(value or "").strip()[:limit]


# Clean a skills list: remove blanks and duplicates.
def clean_skills(value):
    if not isinstance(value, list):
        return []
    seen, out = set(), []
    for item in value[:50]:
        skill = clean_text(item, 60)
        if skill and skill.lower() not in seen:
            seen.add(skill.lower())
            out.append(skill)
    return out
