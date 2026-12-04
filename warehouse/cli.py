import click
from flask.cli import with_appcontext
from sqlalchemy import delete, func, select

from .extensions import db
from .generator import make_random_product
from .models import Product

SEED_COUNT = 10


@click.command("seed")
@click.option("--reset", is_flag=True, help="Видалити всі товари й створити заново.")
@with_appcontext
def seed(reset):
    
    existing = db.session.scalar(select(func.count()).select_from(Product))

    if existing and not reset:
        click.echo(f"На складі вже є {existing} товарів, нічого не додано. "
                   "Використайте --reset, щоб почати заново.")
        return

    if reset:
        db.session.execute(delete(Product))

    db.session.add_all([make_random_product() for _ in range(SEED_COUNT)])
    db.session.commit()
    click.echo(f"Створено {SEED_COUNT} товарів.")
