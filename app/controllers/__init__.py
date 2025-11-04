"""Register all blueprints."""
from flask import Flask

from app.controllers.health_controller import health_bp, serverstart_bp
from app.controllers.animation_controller import animation_bp


def register_blueprints(app: Flask) -> None:
    """Register all application blueprints."""
    app.register_blueprint(health_bp)
    app.register_blueprint(animation_bp, url_prefix="/api/v1")
    app.register_blueprint(serverstart_bp,url_prefix="/")

