"""Custom exception classes and error handlers."""
from flask import jsonify
from typing import Tuple


class ValidationError(Exception):
    """Raised when request validation fails."""
    pass


class ServiceError(Exception):
    """Raised when a service operation fails."""
    pass


class AIClientConfigurationError(Exception):
    """Raised when AI client configuration is invalid."""
    pass


def register_error_handlers(app) -> None:
    """Register error handlers for the Flask app."""
    
    @app.errorhandler(ValidationError)
    def handle_validation_error(e: ValidationError) -> Tuple[dict, int]:
        """Handle validation errors."""
        return jsonify({"error": str(e), "success": False}), 400
    
    @app.errorhandler(ServiceError)
    def handle_service_error(e: ServiceError) -> Tuple[dict, int]:
        """Handle service errors."""
        return jsonify({"error": str(e), "success": False}), 500
    
    @app.errorhandler(AIClientConfigurationError)
    def handle_ai_config_error(e: AIClientConfigurationError) -> Tuple[dict, int]:
        """Handle AI client configuration errors."""
        return jsonify({"error": str(e), "success": False}), 500
    
    @app.errorhandler(404)
    def handle_not_found(e) -> Tuple[dict, int]:
        """Handle 404 errors."""
        return jsonify({"error": "Endpoint not found", "success": False}), 404
    
    @app.errorhandler(500)
    def handle_internal_error(e) -> Tuple[dict, int]:
        """Handle 500 errors."""
        return jsonify({"error": "Internal server error", "success": False}), 500

