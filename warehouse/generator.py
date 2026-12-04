import random
from decimal import Decimal

from .models import Product

# (назва, тип, бренди, матеріали, (мін. ціна, макс. ціна))
CATALOG = [
    ("Акустична гітара", "Струнні", ["Yamaha", "Fender", "Taylor", "Martin"],
     ["Ялина", "Червоне дерево"], (150, 900)),
    ("Електрогітара", "Струнні", ["Fender", "Gibson", "Ibanez", "Epiphone"],
     ["Вільха", "Червоне дерево", "Клен"], (250, 2500)),
    ("Бас-гітара", "Струнні", ["Fender", "Ibanez", "Squier"],
     ["Вільха", "Ясен"], (200, 1800)),
    ("Укулеле", "Струнні", ["Kala", "Cordoba", "Lanikai"],
     ["Махагоні", "Клен"], (60, 350)),
    ("Скрипка", "Струнні", ["Stentor", "Yamaha", "Cremona"],
     ["Клен", "Ялина"], (120, 1500)),
    ("Барабанна установка", "Ударні", ["Pearl", "Tama", "Yamaha", "Mapex"],
     ["Береза", "Клен", "Тополя"], (400, 3000)),
    ("Цифрове піаніно", "Клавішні", ["Yamaha", "Roland", "Casio", "Korg"],
     ["Пластик", "Дерево"], (300, 2500)),
    ("Флейта", "Духові", ["Yamaha", "Jupiter", "Gemeinhardt"],
     ["Нікель", "Срібло"], (150, 1200)),
    ("Саксофон", "Духові", ["Yamaha", "Selmer", "Jupiter"],
     ["Латунь"], (500, 3500)),
    ("Труба", "Духові", ["Bach", "Yamaha", "Jupiter"],
     ["Латунь"], (250, 2000)),
    ("Губна гармоніка", "Духові", ["Hohner", "Suzuki"],
     ["Пластик", "Латунь"], (15, 120)),
]


def make_random_product() -> Product:
    name, kind, brands, materials, (low, high) = random.choice(CATALOG)
    cents = random.randint(low * 100, high * 100)
    return Product(
        name=name,
        instrument_type=kind,
        brand=random.choice(brands),
        material=random.choice(materials),
        price=Decimal(cents) / 100,
    )
