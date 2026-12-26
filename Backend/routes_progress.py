"""He file kay karta: progress che API routes.
Roadmap step complete tick kele ki ikde save hota, parat vachta yeta.
"""
from flask import Blueprint, g, jsonify

from auth import auth_required
from database import get_db
from helpers import clean_text, error, json_body

bp = Blueprint("progress", __name__)


@bp.route("/api/progress", methods=["GET"])
@auth_required
def get_progress():
    conn = get_db()
    rows = conn.execute(
        "SELECT skill, completed FROM progress_items WHERE user_id = ? ORDER BY skill",
        (g.user["id"],),
    ).fetchall()
    conn.close()
    items = [{"skill": r["skill"], "completed": bool(r["completed"])} for r in rows]
    done = sum(1 for i in items if i["completed"])
    percentage = round(done / len(items) * 100) if items else 0
    return jsonify({"success": True, "items": items, "completed": done,
                    "total": len(items), "percentage": percentage})


@bp.route("/api/progress", methods=["POST"])
@auth_required
def save_progress():
    data = json_body()
    skill = clean_text(data.get("skill"), 120)
    if not skill:
        return error("Skill name is required.")
    completed = 1 if data.get("completed") else 0
    conn = get_db()
    conn.execute(
        """INSERT INTO progress_items (user_id, skill, completed) VALUES (?, ?, ?)
           ON CONFLICT(user_id, skill) DO UPDATE SET completed = excluded.completed""",
        (g.user["id"], skill, completed),
    )
    conn.commit()
    conn.close()
    return jsonify({"success": True, "message": "Progress saved",
                    "skill": skill, "completed": bool(completed)})
