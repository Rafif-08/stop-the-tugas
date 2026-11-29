"""Calendar and agenda route declarations."""

from flask import Blueprint

from app.routes._placeholder import not_implemented

calendar_bp = Blueprint("calendar", __name__, url_prefix="/api/calendar")

calendar_bp.add_url_rule(
    "/month",
    endpoint="get_month",
    view_func=not_implemented,
    methods=["GET"],
)
calendar_bp.add_url_rule(
    "/day",
    endpoint="get_day",
    view_func=not_implemented,
    methods=["GET"],
)
calendar_bp.add_url_rule(
    "/agendas",
    endpoint="create_agenda",
    view_func=not_implemented,
    methods=["POST"],
)
calendar_bp.add_url_rule(
    "/agendas/<int:agenda_id>",
    endpoint="delete_agenda",
    view_func=not_implemented,
    methods=["DELETE"],
)
