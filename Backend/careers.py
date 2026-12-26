"""He file kay karta: career data aani sagli career logic (Python).
Skill-gap calculation aani
assessment varun career match scoring — sagla logic ikde ahe.
Frontend fakt result dakhavto, calculation Python karto.
"""
from helpers import clean_skills, now_iso

from career_data import CAREERS  # career chi list career_data.py madhe ahe

# Skills lahan aksharat karun set banavto, compare karayla sopa padta.
def normalize_skills(skills):
    return {s.strip().lower() for s in clean_skills(skills)}


# User kade konta skill ahe, konta nahi, readiness % kiti — he calculate karto.
def calculate_skill_gap(career, user_skills):
    required = CAREERS[career]["skills"]
    normalized = normalize_skills(user_skills)
    matched = [s for s in required if s.lower() in normalized]
    missing = [s for s in required if s.lower() not in normalized]
    score = round((len(matched) / len(required)) * 100) if required else 0
    priority = "High" if score < 40 else "Medium" if score < 70 else "Low"
    return {"required": required, "matched": matched, "missing": missing,
            "score": score, "priority": priority}


# Frontend la pathavaycha full analysis result banavto.
def analysis_payload(career, skills, name="", education=""):
    result = calculate_skill_gap(career, skills)
    return {
        "success": True,
        "profile": {"name": name, "education": education},
        "target_career": career,
        "career": career,
        "required_skills": result["required"],
        "matched_skills": result["matched"],
        "missing_skills": result["missing"],
        "skill_gap_count": len(result["missing"]),
        "skill_gap": {
            "total_required": len(result["required"]),
            "matched": len(result["matched"]),
            "missing": len(result["missing"]),
        },
        "readiness_score": result["score"],
        "readiness": {"score": result["score"], "priority": result["priority"]},
        "priority": result["priority"],
        "priority_skills": result["missing"][:3],
        "roadmap": CAREERS[career]["roadmap"],
        "courses": CAREERS[career]["courses"],
        "projects": CAREERS[career]["projects"],
        "resources": {"courses": CAREERS[career]["courses"],
                      "projects": CAREERS[career]["projects"]},
        "timestamp": now_iso(),
    }


# Assessment answers la points: interest/activity nusar career la marks.
# He rule-based scoring ahe, AI model nahi.
INTEREST_WEIGHTS = {
    "Technology": {"Full Stack Developer": 30, "AI/ML Engineer": 25, "DevOps": 20, "Data Scientist": 15, "Data Analyst": 10},
    "Science": {"Data Scientist": 30, "AI/ML Engineer": 25, "Data Analyst": 20},
    "Business": {"Data Analyst": 30, "Full Stack Developer": 10, "Data Scientist": 10},
    "Arts & Design": {"Full Stack Developer": 25, "Data Analyst": 10},
    "Teaching": {"Data Analyst": 10, "Full Stack Developer": 10},
    "Healthcare": {"Data Scientist": 20, "AI/ML Engineer": 15, "Data Analyst": 15},
    "Nature & Environment": {"Data Scientist": 20, "Data Analyst": 15, "AI/ML Engineer": 10},
}
ACTIVITY_WEIGHTS = {
    "Coding / Building apps": {"Full Stack Developer": 25, "AI/ML Engineer": 15, "DevOps": 15},
    "Working with data & numbers": {"Data Analyst": 25, "Data Scientist": 25, "AI/ML Engineer": 15},
    "Designing screens & visuals": {"Full Stack Developer": 20, "Data Analyst": 10},
    "Fixing systems & tools": {"DevOps": 25, "Full Stack Developer": 10},
    "Research & experiments": {"Data Scientist": 20, "AI/ML Engineer": 20},
}


# Local recommendation engine: interests + activities + skills varun
# pratyek career la score deto aani karan (reasons) pan deto.
# AI key nasla tar hech vaparta.
def recommend_local(interests, activities, skills):
    """Local rule-based recommendation engine (no AI model).

    Scores every career from interests, activities and known skills and
    explains each match in plain words. Used when no AI API key is set,
    and as a safe fallback if the AI API fails.
    """
    scores = {career: 20 for career in CAREERS}  # small base so nothing shows 0%
    reasons = {career: [] for career in CAREERS}
    for interest in interests:
        for career, pts in INTEREST_WEIGHTS.get(interest, {}).items():
            scores[career] += pts
            reasons[career].append(f"You selected interest: {interest}")
    for activity in activities:
        for career, pts in ACTIVITY_WEIGHTS.get(activity, {}).items():
            scores[career] += pts
            reasons[career].append(f"You enjoy: {activity}")
    for career in CAREERS:
        gap = calculate_skill_gap(career, skills)
        scores[career] += round(gap["score"] * 0.3)
        if gap["matched"]:
            reasons[career].append(
                "You already know: " + ", ".join(gap["matched"][:3]))
        if gap["missing"]:
            reasons[career].append(
                "Next skills to learn: " + ", ".join(gap["missing"][:3]))
    matches = []
    for career, score in scores.items():
        matches.append({
            "career": career,
            "match": min(98, score),
            "reasons": reasons[career][:4] or ["Based on your assessment answers"],
            "roadmap": CAREERS[career]["roadmap"],
            "next_steps": CAREERS[career]["roadmap"][:2],
        })
    return sorted(matches, key=lambda x: x["match"], reverse=True)
