"""Reminder and Web Push route declarations."""

from flask import Blueprint

from app.routes._placeholder import not_implemented

reminder_bp = Blueprint("reminder", __name__, url_prefix="/api/reminders")

reminder_bp.add_url_rule(
    "/vapid-public-key",
    endpoint="get_vapid_public_key",
    view_func=not_implemented,
    methods=["GET"],
)
reminder_bp.add_url_rule(
    "/subscribe",
    endpoint="subscribe",
    view_func=not_implemented,
    methods=["POST"],
)
reminder_bp.add_url_rule(
    "/unsubscribe",
    endpoint="unsubscribe",
    view_func=not_implemented,
    methods=["POST"],
)
reminder_bp.add_url_rule(
    "/cron/dispatch",
    endpoint="cron_dispatch",
    view_func=not_implemented,
    methods=["GET"],
)
