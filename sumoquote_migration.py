"""
SumoQuote migration API routes (Express-style router).
Placeholder module for migration-specific endpoints; extend as needed.
"""
from flask import Blueprint, jsonify

sumoquote_migration_bp = Blueprint(
    "sumoquote_migration",
    __name__,
    url_prefix="/api/sumoquote-migration",
)


@sumoquote_migration_bp.route("/test", methods=["GET"])
def test():
    """Test GET API — verifies the SumoQuote migration blueprint is mounted."""
    return jsonify({
        "msg": "sumoquote migration ok",
        "route": "/api/sumoquote-migration/test",
    })
