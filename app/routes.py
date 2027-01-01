from flask import Blueprint, jsonify, request
from sqlalchemy import text

from .models import Item, db

bp = Blueprint("main", __name__)


@bp.get("/")
def index():
    return "<h1>Inventory API</h1><p>Status: running</p><p>Version: 1.1.0</p>"


@bp.get("/health")
def health():
    return jsonify(status="ok")


@bp.get("/ready")
def ready():
    try:
        db.session.execute(text("SELECT 1"))
    except Exception:
        return jsonify(status="not ready", database="unreachable"), 503
    return jsonify(status="ready", database="ok")


def validate_payload(data, partial=False):
    if not isinstance(data, dict):
        return "JSON body is required"
    if not partial or "name" in data:
        if not str(data.get("name", "")).strip():
            return "name is required"
    for field in ("quantity", "price_cents"):
        if field in data:
            if not isinstance(data[field], int) or data[field] < 0:
                return f"{field} must be a non-negative integer"
    return None


@bp.get("/api/items")
def list_items():
    items = Item.query.order_by(Item.id).all()
    return jsonify([item.to_dict() for item in items])


@bp.post("/api/items")
def create_item():
    data = request.get_json(silent=True)
    error = validate_payload(data)
    if error:
        return jsonify(error=error), 400
    item = Item(
        name=data["name"].strip(),
        quantity=data.get("quantity", 0),
        price_cents=data.get("price_cents", 0),
    )
    db.session.add(item)
    db.session.commit()
    return jsonify(item.to_dict()), 201


@bp.get("/api/items/<int:item_id>")
def get_item(item_id):
    item = db.get_or_404(Item, item_id)
    return jsonify(item.to_dict())


@bp.patch("/api/items/<int:item_id>")
def update_item(item_id):
    item = db.get_or_404(Item, item_id)
    data = request.get_json(silent=True)
    error = validate_payload(data, partial=True)
    if error:
        return jsonify(error=error), 400
    if "name" in data:
        item.name = data["name"].strip()
    if "quantity" in data:
        item.quantity = data["quantity"]
    if "price_cents" in data:
        item.price_cents = data["price_cents"]
    db.session.commit()
    return jsonify(item.to_dict())


@bp.delete("/api/items/<int:item_id>")
def delete_item(item_id):
    item = db.get_or_404(Item, item_id)
    db.session.delete(item)
    db.session.commit()
    return "", 204
