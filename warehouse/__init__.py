from flask import Flask

from .config import Config
from .extensions import db, migrate


def create_app(config_class=Config, database_uri=None):

    app = Flask(__name__)
    app.config.from_object(config_class)
    app.config.from_prefixed_env() 
    if database_uri is not None:
        app.config["SQLALCHEMY_DATABASE_URI"] = database_uri

    app.json.ensure_ascii = False  

    db.init_app(app)
    migrate.init_app(app, db)

    from . import models  
    from .api import api_bp
    from .cli import seed
    from .views import bp

    app.register_blueprint(bp)
    app.register_blueprint(api_bp)
    app.cli.add_command(seed)

    return app
