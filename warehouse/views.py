from flask import Blueprint, abort, flash, redirect, render_template, url_for
from sqlalchemy import func, select

from .extensions import db
from .generator import make_random_product
from .models import Product

bp = Blueprint("main", __name__)

MIN_COUNT = 1
MAX_COUNT = 100


@bp.get("/")
def index():
    return redirect(url_for("main.products"))


@bp.get("/products")
def products():
    items = db.session.scalars(select(Product).order_by(Product.id)).all()
    total = db.session.scalar(select(func.count()).select_from(Product))
    return render_template("products.html", products=items, total=total)


# Лише POST: GET змінював би стан сервера, а роботи, антивіруси й
# попереднє завантаження сторінок відкривають посилання самі.
@bp.post("/replenish/<int:count>")
def replenish(count):
    # <int:count> не приймає "-1": це 404 від маршрутизатора Werkzeug
    # ще до виклику цієї функції. А 0 і 101 — валідні int, тож 400 даємо ми.
    if not MIN_COUNT <= count <= MAX_COUNT:
        abort(400, description=f"Кількість має бути від {MIN_COUNT} до {MAX_COUNT}.")

    db.session.add_all([make_random_product() for _ in range(count)])
    db.session.commit()  # один commit на всі записи

    flash(f"Додано {count} нових записів")
    return redirect(url_for("main.products"))  # Post/Redirect/Get
