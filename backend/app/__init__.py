"""Flask application factory."""
from flask import Flask

from .config import Config
from .routes.health import health_bp


def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)
    app.register_blueprint(health_bp, url_prefix=app.config["API_PREFIX"])
    return app
