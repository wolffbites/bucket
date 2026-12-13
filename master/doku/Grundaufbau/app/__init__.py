from flask import Flask
from app.config import Config


def create_app(config=Config):
    app = Flask(__name__, static_folder=None, template_folder=None)
    app.config.from_object(config)

    from app.base import base_bp
    app.register_blueprint(base_bp)

    from app.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix="/auth")

    return app