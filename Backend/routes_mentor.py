"""He file kay karta: AI Mentor chat cha API route.
POST /api/mentor/chat — student prashna pathavto, mentor answer deto.
Key asel tar Gemini, nasel tar local logic. Source spashta sangto.
"""
from flask import Blueprint, g, jsonify

from auth import auth_required
from helpers import clean_text, error, json_body
from mentor import ask_gemini, local_answer, student_context

bp = Blueprint("mentor", __name__)


@bp.route("/api/mentor/chat", methods=["POST"])
@auth_required
def mentor_chat():
    data = json_body()
    message = clean_text(data.get("message"), 500)
    if not message:
        return error("Please type a question for your mentor.")
    if len(str(data.get("message", ""))) > 500:
        return error("Your question is too long. Please keep it under 500 characters.")
    ctx = student_context(g.user)
    reply, ai_status = ask_gemini(message, ctx)
    if reply:
        return jsonify({"success": True, "source": "gemini", "reply": reply})
    source = "local_no_key" if ai_status == "no_key" else "local_fallback"
    return jsonify({"success": True, "source": source,
                    "reply": local_answer(message, ctx)})
