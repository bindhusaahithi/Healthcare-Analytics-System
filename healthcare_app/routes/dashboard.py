from __future__ import annotations

from flask import Blueprint, jsonify, render_template

from ..services.analytics import build_dashboard_payload

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
def index():
    payload = build_dashboard_payload()
    return render_template("dashboard.html", payload=payload)


@dashboard_bp.route("/api/dashboard")
def dashboard_api():
    return jsonify(build_dashboard_payload())
