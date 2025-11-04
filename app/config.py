"""Application configuration."""
import os
from typing import Optional


class Config:
    """Base configuration."""
    # Server
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    DEBUG: bool = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    
    # AI Provider
    AI_PROVIDER: str = os.getenv("AI_PROVIDER", "replicate")
    
    # Replicate
    REPLICATE_API_TOKEN: Optional[str] = os.getenv("REPLICATE_API_TOKEN")
    REPLICATE_MODEL: Optional[str] = os.getenv("REPLICATE_MODEL")
    
    # Generic HTTP AI API
    AI_API_URL: Optional[str] = os.getenv("AI_API_URL")


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False


class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True
    DEBUG = True


# Configuration mapping
config_mapping = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
    "default": DevelopmentConfig,
}

