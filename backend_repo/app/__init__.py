import os

from dotenv import load_dotenv
from flask import Flask

from app.attendance.routes import bp as attendance_bp
from app.health import bp as health_bp
from app import models
from app.extensions import db, migrate

load_dotenv()


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(attendance_bp)
    app.register_blueprint(health_bp)
    return app