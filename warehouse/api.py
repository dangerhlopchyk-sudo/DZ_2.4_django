from flask import Blueprint, jsonify
from sqlalchemy import select

from .extensions import db
from .models import Product

api_bp = Blueprint("api", __name__, url_prefix="/api")


def serialize(product: Product) -> dict:
    return {
        "id": product.id,
        "name": product.name,
        "instrument_type": product.instrument_type,
        "brand": product.brand,
        "material": product.material,
        "price": f"{product.price:.2f}",  
    }


@api_bp.get("/products")
def list_products():
    items = db.session.scalars(select(Product).order_by(Product.id)).all()
    return jsonify([serialize(p) for p in items])


@api_bp.get("/products/<int:product_id>")
def get_product(product_id):
    product = db.session.get(Product, product_id)
    if product is None:
        return jsonify(error="Товар не знайдено"), 404
    return jsonify(serialize(product))
