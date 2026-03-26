import os

from flask import Flask
from flask_cors import CORS
from flask_socketio import SocketIO

from .config import config_by_name

socketio = SocketIO()


def create_app(config_name=None):
    if config_name is None:
        config_name = os.getenv("FLASK_ENV", "development")

    app = Flask(__name__)
    app.config.from_object(config_by_name.get(config_name, config_by_name["development"]))

    cors_origins = app.config.get("CORS_ORIGINS", ["http://localhost:3000"])

    CORS(app, resources={r"/api/*": {"origins": cors_origins}})
    socketio.init_app(app, cors_allowed_origins=cors_origins)

    from .api import api_bp

    app.register_blueprint(api_bp, url_prefix="/api")

    return app
