from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


# Створюємо без застосунку; підключаються через init_app() у create_app().
db = SQLAlchemy(model_class=Base)
migrate = Migrate()
