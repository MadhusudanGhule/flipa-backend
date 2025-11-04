"""Request validation utilities."""
from app.models.interpolate import InterpolateRequest
from app.utils.image import is_base64_image, ensure_base64_payload
from app.errors import ValidationError


def validate_interpolate_request(request_model: InterpolateRequest) -> None:
    """
    Validate interpolation request.
    
    Args:
        request_model: InterpolateRequest to validate
        
    Raises:
        ValidationError: If validation fails
    """
    ensure_base64_payload(request_model.frame1, request_model.frame2)
    
    if not is_base64_image(request_model.frame1):
        raise ValidationError(
            "Invalid frame1. Expected base64-encoded image (optionally data URL)."
        )
    
    if not is_base64_image(request_model.frame2):
        raise ValidationError(
            "Invalid frame2. Expected base64-encoded image (optionally data URL)."
        )

