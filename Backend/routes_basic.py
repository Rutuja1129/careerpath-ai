"""He file kay karta: basic API routes.
Server chalu ahe ka (health) aani career list — he don simple routes.
"""
from flask import Blueprint, jsonify

from careers import CAREERS

bp = Blueprint("basic", __name__)


@bp.route("/")
def home():
    return jsonify({"success": True, "message": "CareerPath AI Backend is running",
                    "version": "3.1"})


@bp.route("/api/health", methods=["GET"])
def health():
    return jsonify({"success": True, "status": "online",
                    "service": "CareerPath AI Backend"})


@bp.route("/api/careers", methods=["GET"])
def get_careers():
    return jsonify({"success": True, "count": len(CAREERS),
                    "careers": list(CAREERS.keys())})
