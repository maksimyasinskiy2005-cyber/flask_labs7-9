from flask import Blueprint, jsonify
from sqlalchemy import select
from app import db
from app.products.models import Category, Product

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    categories = db.session.execute(select(Category)).scalars().all()
    products = db.session.execute(select(Product)).scalars().all()
    return jsonify({
        "categories": [{"id": c.id, "name": c.name} for c in categories],
        "products": [
            {
                "id": p.id,
                "name": p.name,
                "price": p.price,
                "active": p.active,
                "category_id": p.category_id,
                "created_at": str(p.created_at),
            }
            for p in products
        ],
    })
