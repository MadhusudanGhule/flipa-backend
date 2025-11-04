"""Flask application factory with MVC structure."""
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

from app.config import Config
from app.controllers import register_blueprints
from app.errors import register_error_handlers


load_dotenv()


def create_app(config_class=Config) -> Flask:
    """Create and configure Flask application."""
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Enable CORS
    CORS(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register blueprints (controllers)
    register_blueprints(app)
    
    return app

