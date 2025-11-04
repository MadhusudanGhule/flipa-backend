"""Animation frame interpolation service."""
import os
from typing import Optional

from app.services.ai_client import AIClient
from app.errors import ServiceError


class AnimationService:
    """Service for animation frame interpolation."""
    
    def __init__(self):
        """Initialize animation service."""
        self.ai_client = AIClient()
    
    def interpolate(
        self,
        frame1_b64: str,
        frame2_b64: str,
        provider: Optional[str] = None,
        model: Optional[str] = None,
    ) -> str:
        """
        Interpolate a frame between two input frames.
        
        Args:
            frame1_b64: Base64 encoded first frame
            frame2_b64: Base64 encoded second frame
            provider: AI provider to use (replicate, http)
            model: Optional model override
            
        Returns:
            Base64 encoded interpolated frame
            
        Raises:
            ServiceError: If interpolation fails
        """
        try:
            provider = provider or os.getenv("AI_PROVIDER", "replicate")
            return self.ai_client.interpolate_frames(
                frame1_b64=frame1_b64,
                frame2_b64=frame2_b64,
                provider=provider,
                model=model,
            )
        except Exception as e:
            raise ServiceError(f"Failed to interpolate frames: {str(e)}") from e

