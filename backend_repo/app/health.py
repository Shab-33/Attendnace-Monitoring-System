from flask import Blueprint, jsonify
from sqlalchemy import text

from app.extensions import db

bp = Blueprint("health", __name__)


@bp.route("/api/health")
def health():
    name = db.session.execute(text("SELECT current_database()")).scalar()
    return jsonify({"database": name})