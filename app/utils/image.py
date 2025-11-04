"""Image and base64 utilities."""
import base64
from typing import Optional


def is_base64_image(value: Optional[str]) -> bool:
    """Check if value is a valid base64 image."""
    if not value or not isinstance(value, str):
        return False
    if value.startswith("data:image/") and ";base64," in value:
        value = value.split(",", 1)[1]
    try:
        base64.b64decode(value, validate=True)
        return True
    except Exception:
        return False


def strip_data_url_prefix(b64_or_data_url: str) -> str:
    """Strip data URL prefix from base64 string."""
    if b64_or_data_url.startswith("data:image/") and ";base64," in b64_or_data_url:
        return b64_or_data_url.split(",", 1)[1]
    return b64_or_data_url


def ensure_base64_payload(frame1_b64: Optional[str], frame2_b64: Optional[str]) -> None:
    """Ensure both frames are provided."""
    if not frame1_b64 or not frame2_b64:
        raise ValueError("Missing required fields: 'frame1' and 'frame2'.")

