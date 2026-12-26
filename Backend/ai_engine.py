"""He file kay karta: khara AI (Google Gemini) call.
GEMINI_API_KEY set asel tar Gemini recommendation banavto.
Key nasel kinva API fail zala tar None return karto,
mag careers.py cha local logic answer deto. Website kadhi padat nahi.
"""
import json
import os
import urllib.request

from careers import CAREERS
from helpers import clean_text


# Gemini la student chi mahiti pathavun top 3 careers magto.
def recommend_with_gemini(profile, answers, skills, local_matches):
    """Call Google Gemini if GEMINI_API_KEY is set. Returns None on any
    problem so the caller can fall back to the local engine."""
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None
    model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash").strip()
    prompt = (
        "You are a career counsellor for an Indian college student. "
        "Use ONLY these careers: " + ", ".join(CAREERS.keys()) + ". "
        "Student profile: " + json.dumps(profile) + ". "
        "Assessment answers: " + json.dumps(answers) + ". "
        "Known skills: " + json.dumps(skills) + ". "
        "Reply with ONLY valid JSON, no markdown, in this shape: "
        '{"recommendations":[{"career":"...","match":85,'
        '"reasons":["...","..."],"next_steps":["...","..."]}]} '
        "Give the top 3 careers, match as a number 0-98, reasons simple "
        "and personal, next_steps practical for a beginner."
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
        text = payload["candidates"][0]["content"]["parts"][0]["text"]
        text = text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        parsed = json.loads(text)
        recs = []
        for item in parsed.get("recommendations", []):
            career = clean_text(item.get("career"))
            if career not in CAREERS:
                continue
            recs.append({
                "career": career,
                "match": max(0, min(98, int(item.get("match", 0)))),
                "reasons": [clean_text(r, 200) for r in item.get("reasons", []) if clean_text(r)][:4],
                "roadmap": CAREERS[career]["roadmap"],
                "next_steps": [clean_text(r, 200) for r in item.get("next_steps", []) if clean_text(r)][:4]
                              or CAREERS[career]["roadmap"][:2],
            })
        return recs[:3] or None
    except Exception:
        return None  # never crash: caller falls back to local engine
