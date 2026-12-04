from decimal import Decimal

from sqlalchemy import Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from .extensions import db


class Product(db.Model):

    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    instrument_type: Mapped[str] = mapped_column(String(50))
    brand: Mapped[str] = mapped_column(String(50))
    material: Mapped[str] = mapped_column(String(50))
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    def __repr__(self) -> str:
        return f"<Product {self.id}: {self.name} ({self.brand}) {self.price}>"
