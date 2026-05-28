from __future__ import annotations

from flask import Flask
from sqlalchemy.exc import OperationalError

from config import Config

from .extensions import db
from .models import PatientEncounter
from .routes.dashboard import dashboard_bp
from .services.seed import load_processed_csv


def create_app() -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    db.init_app(app)
    app.register_blueprint(dashboard_bp)

    with app.app_context():
        try:
            db.create_all()
        except OperationalError as exc:
            if "already exists" not in str(exc).lower():
                raise
        if app.config["SEED_ON_STARTUP"] and PatientEncounter.query.count() == 0:
            load_processed_csv(app.config["PROCESSED_DATA_PATH"])

    @app.cli.command("seed-data")
    def seed_data_command() -> None:
        inserted = load_processed_csv(app.config["PROCESSED_DATA_PATH"])
        print(f"Loaded {inserted} curated encounters into the database.")

    return app
