"""He file kay karta: login security.
Password hashing, login token banavne, aani "login ahe ka" check.
Plain password kadhi save hot nahi, fakt hash save hoto.
"""
import hashlib
import json
import secrets
from datetime import datetime, timedelta, timezone
from functools import wraps

from flask import g, request
from werkzeug.security import check_password_hash, generate_password_hash

from database import get_db
from helpers import error, now_iso

TOKEN_DAYS = 30


# Password cha hash banavto (original password save karat nahi).
def hash_password(password):
    return generate_password_hash(password)


# User ne dilela password hash sobat match hoto ka te check karto.
def verify_password(password_hash, password):
    return check_password_hash(password_hash, password)


# User chi safe mahiti frontend la pathavto (password hash nahi).
def public_user(row):
    return {
        "id": row["id"],
        "name": row["name"],
        "email": row["email"],
        "education": row["education"] or "",
        "location": row["location"] or "",
        "interests": row["interests"] or "",
        "skills": json.loads(row["skills"] or "[]"),
        "target_career": row["target_career"] or "",
    }


# Login nantar ek secret token deto. Database madhe fakt tyacha hash asto.
def issue_token(user_id):
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    expires = (datetime.now(timezone.utc) + timedelta(days=TOKEN_DAYS)).isoformat()
    conn = get_db()
    conn.execute(
        "INSERT INTO auth_tokens (token_hash, user_id, expires_at) VALUES (?, ?, ?)",
        (token_hash, user_id, expires),
    )
    conn.commit()
    conn.close()
    return token


# He decorator lavlela route fakt login kelelya user sathi chalto.
def auth_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        header = request.headers.get("Authorization", "")
        if not header.startswith("Bearer "):
            return error("Please log in first.", 401)
        token_hash = hashlib.sha256(header[7:].strip().encode()).hexdigest()
        conn = get_db()
        row = conn.execute(
            """SELECT u.* FROM auth_tokens t JOIN users u ON u.id = t.user_id
               WHERE t.token_hash = ? AND t.expires_at > ?""",
            (token_hash, now_iso()),
        ).fetchone()
        conn.close()
        if row is None:
            return error("Session expired. Please log in again.", 401)
        g.user = row
        g.token_hash = token_hash
        return view(*args, **kwargs)

    return wrapped
