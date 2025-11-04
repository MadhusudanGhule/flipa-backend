"""Main entry point for Flask application."""
import os
from app import create_app
from app.config import config_mapping


if __name__ == "__main__":
    # Get environment from env var or default to development
    env = os.getenv("FLASK_ENV", "development")
    config_class = config_mapping.get(env, config_mapping["default"])
    
    app = create_app(config_class=config_class)
    
    # Run the app
    app.run(
        host=config_class.HOST,
        port=config_class.PORT,
        debug=config_class.DEBUG,
    )
