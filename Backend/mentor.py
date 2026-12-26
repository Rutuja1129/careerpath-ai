"""He file kay karta: AI Mentor chat chi logic (Python).
Student prashna vicharto, mentor tyachya career/roadmap/progress nusar answer deto.
GEMINI_API_KEY asel tar Google Gemini answer deto.
Key nasel kinva API fail zala tar local keyword-based logic answer deto —
website kadhi padat nahi, aani source spashta sangto (khota claim nahi).
Website var dista te sagla English madhe ahe.
"""
import json
import os
import urllib.request

from career_data import CAREERS
from careers import calculate_skill_gap, recommend_local
from database import get_db
from helpers import clean_skills, clean_text
from learning_data import LEARNING_PLAN, MODULE_DAYS
from routes_learning import module_id, progress_summary, user_state


# JSON text safe pane vachto; chukicha data asel tar rikama dict/list.
def _loads(value, fallback):
    try:
        parsed = json.loads(value or "")
        return parsed if isinstance(parsed, type(fallback)) else fallback
    except (TypeError, ValueError):
        return fallback


# Student chi mahiti database madhun gheto: profile, latest assessment,
# top career, missing skills, pudcha module aani progress.
# Top career result chya vegveglya shape madhun shodhto; sapadla nahi tar
# assessment answers varun careers.py chya scoring ne parat calculate karto.
def student_context(user):
    conn = get_db()
    row = conn.execute(
        "SELECT answers, result FROM assessments WHERE user_id = ? "
        "ORDER BY id DESC LIMIT 1", (user["id"],)).fetchone()
    conn.close()
    answers = _loads(row["answers"], {}) if row else {}
    result = _loads(row["result"], {}) if row else {}
    skills = clean_skills(result.get("skills") or _loads(user["skills"], []))
    interests = clean_skills(answers.get("interests") or result.get("interests") or
                             [i.strip() for i in (user["interests"] or "").split(",") if i.strip()])
    activities = clean_skills(answers.get("activities", []))

    matches = result.get("matches") if isinstance(result.get("matches"), list) else []
    analysis = result.get("analysis") if isinstance(result.get("analysis"), dict) else {}
    career = (result.get("top_career") or result.get("target_career") or
              analysis.get("target_career") or analysis.get("career") or
              (matches[0].get("career") if matches and isinstance(matches[0], dict) else "") or
              user["target_career"] or "")
    if career not in LEARNING_PLAN and (interests or activities or skills):
        # Stored top career nasel tar answers varun parat scoring kara.
        matches = recommend_local(interests, activities, skills)
        career = matches[0]["career"] if matches else ""
    if career not in LEARNING_PLAN:
        career = ""

    missing = analysis.get("missing_skills") or analysis.get("missing") or []
    if career and not missing:
        missing = calculate_skill_gap(career, skills)["missing"]
    ctx = {
        "name": user["name"],
        "profile": {"name": user["name"], "education": user["education"] or "",
                    "location": user["location"] or "", "interests": interests,
                    "skills": skills},
        "has_assessment": bool(row),
        "assessment_answers": answers,
        "top_career": career,
        "career": career,
        "top_match_percent": (matches[0].get("match") if matches and
                              isinstance(matches[0], dict) else None),
        "missing_skills": missing,
        "progress": None,
        "next_module": None,
        "next_topics": [],
        "next_lecture": None,
        "next_practice": None,
    }
    if career:
        ticks, tests = user_state(user["id"])
        ctx["progress"] = progress_summary(career, ticks, tests)
        # Pudcha incomplete module shodhto — "aaj kay shiku" sathi.
        for i in range(len(LEARNING_PLAN[career])):
            if not ticks.get(module_id(career, i)):
                ctx["next_module"] = {
                    "number": i + 1,
                    "title": CAREERS[career]["roadmap"][i],
                    "day_from": MODULE_DAYS[i][0],
                    "day_to": MODULE_DAYS[i][1],
                }
                ctx["next_topics"] = LEARNING_PLAN[career][i]["topics"]
                ctx["next_lecture"] = CAREERS[career]["courses"][i]
                ctx["next_practice"] = CAREERS[career]["projects"][i]
                break
    return ctx


# Gemini la mentor sarkha prompt pathavto. Fail zala tar None.
def ask_gemini(message, ctx):
    """Returns (reply, status): "gemini", "no_key", or "failed"."""
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None, "no_key"
    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()
    if ctx.get("has_assessment") and ctx.get("top_career"):
        facts = (
            f"IMPORTANT FACTS: The student HAS completed the career assessment. "
            f"The student's top matched career is {ctx['top_career']}. "
            "Never say the career goal is not set, and never ask the student "
            "to choose a career. "
        )
        if ctx.get("next_module"):
            nxt = ctx["next_module"]
            facts += (
                f"The next incomplete roadmap module is Module {nxt['number']}: "
                f"{nxt['title']} (Day {nxt['day_from']}-{nxt['day_to']}). "
                "If the student asks what to study today, answer with this "
                "module, its topics, the lecture and the practice task from "
                "the context. "
            )
    else:
        facts = ("IMPORTANT FACT: The student has not completed the career "
                 "assessment yet. Tell the student to take the Career Test "
                 "first so a top career and roadmap can be created. ")
    prompt = (
        "You are an AI career mentor for a college student. "
        "Answer ONLY career, study, skills, projects and internship questions. "
        "Use simple English. Give short practical steps (max 6 lines). "
        "Refer to the student's roadmap and progress when useful. "
        + facts +
        "Student context (profile, latest assessment answers, top career, "
        "missing skills, next module, progress): " + json.dumps(ctx) + ". "
        "Student question: " + message
    )
    url = ("https://generativelanguage.googleapis.com/v1beta/models/"
           f"{model}:generateContent")
    request_obj = urllib.request.Request(
        url,
        data=json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request_obj, timeout=20) as resp:
            payload = json.loads(resp.read().decode())
        text = payload["candidates"][0]["content"]["parts"][0]["text"].strip()
        reply = clean_text(text, 2000)
        return (reply, "gemini") if reply else (None, "failed")
    except Exception:
        return None, "failed"  # never crash: local mentor answers instead


# Local mentor: keyword baghun, student chya kharya data varun answer deto.
def local_answer(message, ctx):
    text = message.lower()
    career = ctx["career"] or "your target career"
    nxt = ctx["next_module"]

    # Aaj kay shikaycha — pudcha incomplete module.
    if any(w in text for w in ("today", "study plan", "what should i study",
                               "what to study", "next step")):
        if nxt:
            topics = ", ".join(ctx["next_topics"][:3])
            return (f"Today, study Module {nxt['number']}: {nxt['title']} "
                    f"(Day {nxt['day_from']}-{nxt['day_to']} of your {career} plan). "
                    f"Start with: {topics}. Watch the free lecture "
                    f"({ctx['next_lecture']['title']} on {ctx['next_lecture']['source']}), "
                    f"then do the practice task: {ctx['next_practice']}. "
                    "After that, tick the module complete on the Roadmap page and take the test.")
        if not ctx.get("has_assessment") or not ctx.get("career"):
            return ("First take the Career Test (assessment). After that, I will "
                    "tell you exactly what to study today from your top career roadmap.")
        return ("You have completed all modules in your plan. "
                "Revise your projects and start applying for internships.")

    # Roadmap samjavne.
    if "roadmap" in text or "plan" in text:
        if ctx["career"]:
            steps = " → ".join(
                f"{CAREERS[career]['roadmap'][i]} (Day {MODULE_DAYS[i][0]}-{MODULE_DAYS[i][1]})"
                for i in range(4))
            pct = ctx["progress"]["percent"] if ctx["progress"] else 0
            return (f"Your {career} roadmap is a 30-day plan with 4 modules: {steps}. "
                    f"For each module: watch the lecture, do the practice task, "
                    f"tick it complete, then pass the 3-question test. "
                    f"Your progress right now is {pct}%.")
        return ("First take the Career Test. After that you will get a 30-day "
                "roadmap with 4 modules for your top career.")

    # Internship tayari.
    if any(w in text for w in ("internship", "job", "placement", "interview")):
        missing = ", ".join(ctx["missing_skills"][:3]) or "your next module skills"
        return (f"For internships in {career}, do these steps: "
                f"1) Finish your roadmap modules, especially {missing}. "
                "2) Build 2-3 small projects and put them on GitHub. "
                "3) Make a one-page resume with your projects and skills. "
                "4) Practice basic coding questions every day. "
                "5) Apply on Internshala and company career pages. "
                "Never pay a fee for an internship.")

    # Project ideas.
    if "project" in text:
        if ctx["career"]:
            projects = "; ".join(CAREERS[career]["projects"])
            return (f"Good projects for {career}: {projects}. "
                    "Start with the first one, finish it fully, then move to the next. "
                    "Each roadmap module already has one practice project.")
        return ("Take the Career Test first. Then each roadmap module will give "
                "you one practice project for your top career.")

    # Test tayari.
    if "test" in text or "exam" in text or "quiz" in text:
        return ("Each module test has 3 questions. You pass with at least 2 correct answers. "
                "To prepare: watch the module lecture, read the topics list, "
                "and do the practice task. If you fail, do not worry — "
                "watch the lecture again and retry the test.")

    # Ek specific skill shikaycha asel tar (udaharan: React, Python, SQL).
    all_skills = sorted({s for c in CAREERS.values() for s in c["skills"]},
                        key=len, reverse=True)
    for skill in all_skills:
        if skill.lower() in text:
            # Ha skill kontya module madhe ahe te shodhto, lecture link sathi.
            for c_name, modules in LEARNING_PLAN.items():
                for i in range(len(modules)):
                    if skill.lower() in CAREERS[c_name]["roadmap"][i].lower():
                        course = CAREERS[c_name]["courses"][i]
                        return (f"To learn {skill}, follow these steps: "
                                f"1) Watch the free lecture: {course['title']} "
                                f"({course['source']}) - {course['url']} "
                                f"2) Practice daily for 30-45 minutes. "
                                f"3) Build this small project: {CAREERS[c_name]['projects'][i]}. "
                                f"It is Module {i + 1} (Day {MODULE_DAYS[i][0]}-{MODULE_DAYS[i][1]}) "
                                f"in the {c_name} roadmap.")
            return (f"To learn {skill}: start with a free beginner course, "
                    "practice daily, and build one small project with it.")

    # Progress vicharla tar.
    if "progress" in text or "how am i doing" in text:
        if ctx["progress"]:
            p = ctx["progress"]
            return (f"Your progress is {p['percent']}%. "
                    f"Modules completed: {p['modules_done']}/{p['total_modules']}. "
                    f"Tests passed: {p['tests_passed']}/{p['total_modules']}. "
                    f"Plan days completed: {p['days_done']}/{p['total_days']}. "
                    + (f"Next module: {p['next_module']}." if p["next_module"]
                       else "All modules are complete. Great work!"))
        return "Take the Career Test first, then I can track your progress."

    # Default answer.
    return (f"I can help you with your {career} journey. Try asking me: "
            "\"What should I study today?\", \"Explain my roadmap\", "
            "\"How can I prepare for internships?\" or "
            "\"How should I learn React?\"")
