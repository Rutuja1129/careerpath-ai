"""He file kay karta: career mahiti che API routes.
Skills, skill-gap analysis, roadmap, resources aani explanation.
Sagli calculation careers.py madhe hote, he file fakt API ahe.
"""
from flask import Blueprint, jsonify

from careers import CAREERS, analysis_payload
from helpers import clean_skills, clean_text, error, json_body

bp = Blueprint("career", __name__)


@bp.route("/api/career/<path:career>/skills", methods=["GET"])
def get_required_skills(career):
    if career not in CAREERS:
        return error("Career not found.", 404)
    return jsonify({"success": True, "career": career,
                    "required_skills": CAREERS[career]["skills"]})


@bp.route("/api/analyze", methods=["POST"])
@bp.route("/api/career-analysis", methods=["POST"])
def analyze():
    data = json_body()
    career = clean_text(data.get("career"))
    if not career:
        return error("Target career is required.")
    if career not in CAREERS:
        return error("Career not found.", 404)
    return jsonify(analysis_payload(
        career, clean_skills(data.get("skills", [])),
        clean_text(data.get("name"), 100), clean_text(data.get("education"))))


@bp.route("/api/roadmap", methods=["POST"])
def personalized_roadmap():
    data = json_body()
    career = clean_text(data.get("career"))
    if career not in CAREERS:
        return error("Career not found.", 404)
    roadmap = CAREERS[career]["roadmap"]
    return jsonify({"success": True, "career": career,
                    "missing_skills": clean_skills(data.get("missing_skills", [])),
                    "roadmap": roadmap, "total_steps": len(roadmap)})


@bp.route("/api/resources/<path:career>", methods=["GET"])
def get_resources(career):
    if career not in CAREERS:
        return error("Career not found.", 404)
    return jsonify({"success": True, "career": career,
                    "courses": CAREERS[career]["courses"],
                    "projects": CAREERS[career]["projects"]})


@bp.route("/api/adapt-roadmap", methods=["POST"])
def adapt_roadmap():
    data = json_body()
    career = clean_text(data.get("career"))
    if career not in CAREERS:
        return error("Career not found.", 404)
    try:
        score = max(0, min(int(data.get("score", 0)), 100))
    except (ValueError, TypeError):
        score = 0
    full = CAREERS[career]["roadmap"]
    if score < 40:
        level, adapted = "Foundation", full
        recommendation = "Focus on fundamental concepts and core skills first."
    elif score < 70:
        level, adapted = "Intermediate", full[1:] or full
        recommendation = "Focus on missing skills and practical projects."
    else:
        level, adapted = "Advanced", full[2:] or full[-1:]
        recommendation = "Focus on advanced projects, portfolio and interviews."
    return jsonify({"success": True, "career": career, "current_score": score,
                    "learning_level": level,
                    "missing_skills": clean_skills(data.get("missing_skills", [])),
                    "adapted_roadmap": adapted, "recommendation": recommendation})


@bp.route("/api/explanation", methods=["POST"])
def ai_explanation():
    data = json_body()
    career = clean_text(data.get("career"))
    if career not in CAREERS:
        return error("Career not found.", 404)
    try:
        score = max(0, min(int(data.get("score", 0)), 100))
    except (ValueError, TypeError):
        score = 0
    if score < 40:
        text = (f"Your current readiness for {career} is {score}%. Several required "
                "skills are missing, so the roadmap begins with foundational learning.")
    elif score < 70:
        text = (f"Your current readiness for {career} is {score}%. You already have "
                "some relevant skills. Next, focus on missing skills and projects.")
    else:
        text = (f"Your current readiness for {career} is {score}%. You have many of "
                "the listed skills. Next, focus on advanced projects and interviews.")
    return jsonify({"success": True, "career": career, "score": score,
                    "missing_skills": clean_skills(data.get("missing_skills", [])),
                    "explanation": text})
