"""He file kay karta: day-wise learning plan che API routes.
Flow: 30 days plan -> lecture -> practice -> tick -> test -> progress.
Test che correct answers fakt backend madhe check hotat,
frontend la answers kadhich pathavle jat nahit.
Tick progress_items table madhe, test score test_results table madhe save hoto.
"""
from flask import Blueprint, g, jsonify

from auth import auth_required
from career_data import CAREERS
from database import get_db
from helpers import clean_text, error, json_body
from learning_data import LEARNING_PLAN, MODULE_DAYS

bp = Blueprint("learning", __name__)


# Module cha id: career + number, udaharan "Full Stack Developer:m1"
def module_id(career, index):
    return f"{career}:m{index + 1}"


# User che ticks aani test scores database madhun vachto.
def user_state(user_id):
    conn = get_db()
    ticks = {r["skill"]: bool(r["completed"]) for r in conn.execute(
        "SELECT skill, completed FROM progress_items WHERE user_id = ?",
        (user_id,)).fetchall()}
    tests = {r["module_id"]: {"score": r["score"], "passed": bool(r["passed"])}
             for r in conn.execute(
                 "SELECT module_id, score, passed FROM test_results WHERE user_id = ?",
                 (user_id,)).fetchall()}
    conn.close()
    return ticks, tests


# Progress calculation Python madhe hota:
# % = (tick kelele modules + pass tests) / (ekun modules + ekun tests)
def progress_summary(career, ticks, tests):
    total_modules = len(LEARNING_PLAN[career])
    done = passed = days_done = 0
    next_module = None
    for i in range(total_modules):
        mid = module_id(career, i)
        if ticks.get(mid):
            done += 1
            days_done += MODULE_DAYS[i][1] - MODULE_DAYS[i][0] + 1
        elif next_module is None:
            next_module = CAREERS[career]["roadmap"][i]
        if tests.get(mid, {}).get("passed"):
            passed += 1
    total_points = total_modules * 2  # pratyek module: 1 tick + 1 test
    percent = int((done + passed) / total_points * 100 + 0.5) if total_points else 0
    return {"modules_done": done, "total_modules": total_modules,
            "tests_passed": passed, "days_done": days_done,
            "total_days": MODULE_DAYS[-1][1], "percent": percent,
            "next_module": next_module}


@bp.route("/api/learning-plan/<path:career>", methods=["GET"])
@auth_required
def get_learning_plan(career):
    if career not in LEARNING_PLAN:
        return error("Career not found.", 404)
    ticks, tests = user_state(g.user["id"])
    modules = []
    for i, module in enumerate(LEARNING_PLAN[career]):
        mid = module_id(career, i)
        modules.append({
            "id": mid,
            "number": i + 1,
            "title": CAREERS[career]["roadmap"][i],
            "day_from": MODULE_DAYS[i][0],
            "day_to": MODULE_DAYS[i][1],
            "topics": module["topics"],
            "lecture": CAREERS[career]["courses"][i],   # free course link
            "practice": CAREERS[career]["projects"][i],
            # Test questions pathavto, pan correct answer NAHI.
            "test": [{"question": t["question"], "options": t["options"]}
                     for t in module["test"]],
            "completed": bool(ticks.get(mid)),
            "test_result": tests.get(mid),
        })
    return jsonify({"success": True, "career": career, "modules": modules,
                    "progress": progress_summary(career, ticks, tests)})


@bp.route("/api/learning-plan/tick", methods=["POST"])
@auth_required
def tick_module():
    data = json_body()
    career = clean_text(data.get("career"))
    mid = clean_text(data.get("module_id"), 120)
    if career not in LEARNING_PLAN or not mid.startswith(career + ":m"):
        return error("Module not found.", 404)
    completed = 1 if data.get("completed") else 0
    conn = get_db()
    conn.execute(
        """INSERT INTO progress_items (user_id, skill, completed) VALUES (?, ?, ?)
           ON CONFLICT(user_id, skill) DO UPDATE SET completed = excluded.completed""",
        (g.user["id"], mid, completed))
    conn.commit()
    conn.close()
    ticks, tests = user_state(g.user["id"])
    return jsonify({"success": True, "module_id": mid,
                    "completed": bool(completed),
                    "progress": progress_summary(career, ticks, tests)})


@bp.route("/api/learning-plan/test", methods=["POST"])
@auth_required
def submit_test():
    data = json_body()
    career = clean_text(data.get("career"))
    mid = clean_text(data.get("module_id"), 120)
    answers = data.get("answers")
    if career not in LEARNING_PLAN or not mid.startswith(career + ":m"):
        return error("Module not found.", 404)
    try:
        index = int(mid.rsplit(":m", 1)[1]) - 1
        questions = LEARNING_PLAN[career][index]["test"]
    except (ValueError, IndexError):
        return error("Module not found.", 404)
    if not isinstance(answers, list) or len(answers) != len(questions):
        return error("Please answer all the questions.")
    # Answers ikde Python madhe check hotat. Pass = 3 paiki kiman 2 barobar.
    results = [answers[i] == questions[i]["correct"]
               for i in range(len(questions))]
    score = sum(results)
    passed = score >= 2
    conn = get_db()
    # Best score save karto: ekda pass zala ki parat fail zala tari pass rahto.
    old = conn.execute(
        "SELECT score FROM test_results WHERE user_id = ? AND module_id = ?",
        (g.user["id"], mid)).fetchone()
    best = max(score, old["score"] if old else 0)
    conn.execute(
        """INSERT INTO test_results (user_id, module_id, score, passed)
           VALUES (?, ?, ?, ?)
           ON CONFLICT(user_id, module_id)
           DO UPDATE SET score = excluded.score, passed = excluded.passed""",
        (g.user["id"], mid, best, 1 if best >= 2 else 0))
    conn.commit()
    conn.close()
    ticks, tests = user_state(g.user["id"])
    return jsonify({"success": True, "score": score,
                    "total": len(questions), "passed": passed,
                    "results": results,
                    "progress": progress_summary(career, ticks, tests)})
