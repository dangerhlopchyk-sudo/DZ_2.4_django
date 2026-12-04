from decimal import Decimal

import pytest
from sqlalchemy import func, select

from warehouse.extensions import db
from warehouse.models import Product


def count_products(app):
    with app.app_context():
        return db.session.scalar(select(func.count()).select_from(Product))


def add_product(app, name="Гітара", price="49.9"):
    with app.app_context():
        db.session.add(Product(name=name, instrument_type="Струнні",
                               brand="Yamaha", material="Ялина",
                               price=Decimal(price)))
        db.session.commit()


def test_empty_warehouse_page(client):
    response = client.get("/products")
    assert response.status_code == 200
    assert "Склад порожній" in response.get_data(as_text=True)


def test_product_on_page_with_two_decimals(app, client):
    add_product(app, price="49.9")
    html = client.get("/products").get_data(as_text=True)
    assert "Гітара" in html
    assert "49.90" in html
    assert "Усього товарів: <strong>1</strong>" in html


def test_replenish_post_creates_exact_count(app, client):
    response = client.post("/replenish/5")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/products")
    assert count_products(app) == 5


def test_replenish_get_is_not_allowed(app, client):
    response = client.get("/replenish/5")
    assert response.status_code == 405
    assert count_products(app) == 0


@pytest.mark.parametrize("count", [0, 101])
def test_replenish_out_of_range_is_400(app, client, count):
    response = client.post(f"/replenish/{count}")
    assert response.status_code == 400
    assert count_products(app) == 0


def test_replenish_negative_is_404(app, client):
    response = client.post("/replenish/-1")
    assert response.status_code == 404
    assert count_products(app) == 0


def test_flash_message_after_replenish(client):
    response = client.post("/replenish/3", follow_redirects=True)
    assert "Додано 3 нових записів" in response.get_data(as_text=True)


def test_name_is_html_escaped(app, client):
    add_product(app, name="<script>alert(1)</script>")
    html = client.get("/products").get_data(as_text=True)
    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html


def test_api_price_is_string_and_cyrillic_is_not_escaped(app, client):
    add_product(app, name="Скрипка", price="49.9")
    response = client.get("/api/products")
    assert response.status_code == 200
    assert isinstance(response.get_json()[0]["price"], str)
    assert response.get_json()[0]["price"] == "49.90"
    assert "Скрипка" in response.get_data(as_text=True)  # не С...


def test_api_single_product(app, client):
    add_product(app)
    response = client.get("/api/products/1")
    assert response.status_code == 200
    assert response.get_json()["brand"] == "Yamaha"


def test_api_missing_product_is_json_404(client):
    response = client.get("/api/products/999")
    assert response.status_code == 404
    assert response.is_json
    assert "error" in response.get_json()


def test_seed_twice_gives_10_not_20(app):
    runner = app.test_cli_runner()
    runner.invoke(args=["seed"])
    result = runner.invoke(args=["seed"])
    assert count_products(app) == 10
    assert "нічого не додано" in result.output


def test_seed_reset_recreates(app):
    runner = app.test_cli_runner()
    runner.invoke(args=["seed"])
    runner.invoke(args=["seed", "--reset"])
    assert count_products(app) == 10
