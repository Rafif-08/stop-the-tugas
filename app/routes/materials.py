"""Materials route declarations."""

from flask import Blueprint

from app.routes._placeholder import not_implemented

materials_bp = Blueprint("materials", __name__, url_prefix="/api/materials")

materials_bp.add_url_rule(
    "",
    endpoint="list_materials",
    view_func=not_implemented,
    methods=["GET"],
)
materials_bp.add_url_rule(
    "",
    endpoint="create_material",
    view_func=not_implemented,
    methods=["POST"],
)
materials_bp.add_url_rule(
    "/<int:material_id>/file",
    endpoint="get_material_file",
    view_func=not_implemented,
    methods=["GET"],
)
materials_bp.add_url_rule(
    "/<int:material_id>",
    endpoint="delete_material",
    view_func=not_implemented,
    methods=["DELETE"],
)
