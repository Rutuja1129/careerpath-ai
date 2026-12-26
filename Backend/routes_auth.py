"""He file kay karta: account che API routes.
Sign up, login, logout aani password change — he 4 routes ikde ahet.
Password hash aani token cha kam auth.py karto.
"""
import sqlite3

from flask import Blueprint, g, jsonify

from auth import auth_required, hash_password, issue_token, public_user, verify_password
from database import get_db
from helpers import EMAIL_RE, clean_text, error, json_body, now_iso

bp = Blueprint("auth", __name__)


# Navin account banavto. Email already asel tar error deto.
@bp.route("/api/signup", methods=["POST"])
def signup():
    data = json_body()
    name = clean_text(data.get("name"), 100)
    email = clean_text(data.get("email"), 200).lower()
    password = str(data.get("password") or "")
    if len(name) < 2:
        return error("Please enter your full name.")
    if not EMAIL_RE.match(email):
        return error("Please enter a valid email address.")
    if len(password) < 6:
        return error("Password must be at least 6 characters.")
    conn = get_db()
    try:
        cur = conn.execute(
            "INSERT INTO users (name, email, password_hash, created_at) VALUES (?, ?, ?, ?)",
            (name, email, hash_password(password), now_iso()),
        )
        conn.commit()
        user_id = cur.lastrowid
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    except sqlite3.IntegrityError:
        conn.close()
        return error("This email is already registered. Please log in.", 409)
    conn.close()
    return jsonify({"success": True, "message": "Account created.",
                    "token": issue_token(user_id), "user": public_user(row)}), 201


@bp.route("/api/login", methods=["POST"])
def login():
    data = json_body()
    email = clean_text(data.get("email"), 200).lower()
    password = str(data.get("password") or "")
    if not EMAIL_RE.match(email) or not password:
        return error("Please enter your email and password.")
    conn = get_db()
    row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    conn.close()
    if row is None or not verify_password(row["password_hash"], password):
        return error("Email or password is incorrect.", 401)
    return jsonify({"success": True, "message": "Logged in.",
                    "token": issue_token(row["id"]), "user": public_user(row)})


@bp.route("/api/logout", methods=["POST"])
@auth_required
def logout():
    conn = get_db()
    conn.execute("DELETE FROM auth_tokens WHERE token_hash = ?", (g.token_hash,))
    conn.commit()
    conn.close()
    return jsonify({"success": True, "message": "Logged out."})


@bp.route("/api/change-password", methods=["POST"])
@auth_required
def change_password():
    data = json_body()
    current = str(data.get("current_password") or "")
    new = str(data.get("new_password") or "")
    if not verify_password(g.user["password_hash"], current):
        return error("Current password is incorrect.", 401)
    if len(new) < 6:
        return error("New password must be at least 6 characters.")
    conn = get_db()
    conn.execute("UPDATE users SET password_hash = ? WHERE id = ?",
                 (hash_password(new), g.user["id"]))
    # Log out other sessions, keep this one.
    conn.execute("DELETE FROM auth_tokens WHERE user_id = ? AND token_hash != ?",
                 (g.user["id"], g.token_hash))
    conn.commit()
    conn.close()
    return jsonify({"success": True, "message": "Password changed."})
