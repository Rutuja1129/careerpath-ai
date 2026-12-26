"""He file kay karta: profile che API routes.
Login user chi mahiti baghne (/api/me) aani profile save karne.
"""
import json

from flask import Blueprint, g, jsonify, request

from auth import auth_required, public_user
from careers import CAREERS
from database import get_db
from helpers import clean_skills, clean_text, error, json_body

bp = Blueprint("profile", __name__)


@bp.route("/api/me", methods=["GET"])
@auth_required
def me():
    return jsonify({"success": True, "user": public_user(g.user)})


@bp.route("/api/profile", methods=["GET", "POST", "PUT"])
@auth_required
def profile():
    if request.method == "GET":
        return jsonify({"success": True, "profile": public_user(g.user),
                        "user": public_user(g.user)})
    data = json_body()
    name = clean_text(data.get("name", g.user["name"]), 100)
    if len(name) < 2:
        return error("Please enter your full name.")
    education = clean_text(data.get("education", g.user["education"]))
    location = clean_text(data.get("location", g.user["location"]))
    interests = clean_text(data.get("interests", g.user["interests"]), 300)
    skills = clean_skills(data["skills"]) if "skills" in data else json.loads(g.user["skills"] or "[]")
    target = clean_text(data.get("target_career", g.user["target_career"]))
    if target and target not in CAREERS:
        return error("Career not found.", 404)
    conn = get_db()
    conn.execute(
        """UPDATE users SET name=?, education=?, location=?, interests=?,
           skills=?, target_career=? WHERE id=?""",
        (name, education, location, interests, json.dumps(skills), target, g.user["id"]),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM users WHERE id = ?", (g.user["id"],)).fetchone()
    conn.close()
    return jsonify({"success": True, "message": "Profile saved successfully!",
                    "profile": public_user(row), "user": public_user(row)})
