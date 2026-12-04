class Config:
    SECRET_KEY = "dev-secret-change-me"  # у проді задайте FLASK_SECRET_KEY
    SQLALCHEMY_DATABASE_URI = "sqlite:///warehouse.db"  # файл у теці instance/


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "test-secret"
    SQLALCHEMY_DATABASE_URI = "sqlite://"  # SQLite в пам'яті
