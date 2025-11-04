"""Models for frame interpolation requests."""
from typing import Optional
from dataclasses import dataclass


@dataclass
class InterpolateRequest:
    """Request model for frame interpolation."""
    frame1: str
    frame2: str
    provider: Optional[str] = None
    model: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: dict) -> "InterpolateRequest":
        """Create InterpolateRequest from dictionary."""
        return cls(
            frame1=data.get("frame1", ""),
            frame2=data.get("frame2", ""),
            provider=data.get("provider"),
            model=data.get("model"),
        )


@dataclass
class InterpolateResponse:
    """Response model for frame interpolation."""
    frame: str
    success: bool = True
    message: Optional[str] = None
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        result = {"frame": self.frame, "success": self.success}
        if self.message:
            result["message"] = self.message
        return result

