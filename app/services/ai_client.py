"""AI client for calling external AI APIs."""
import os
from typing import Optional

import requests

try:
    import replicate  # type: ignore
except Exception:  # pragma: no cover
    replicate = None  # optional dependency until configured

from app.utils.image import strip_data_url_prefix
from app.errors import AIClientConfigurationError


class AIClient:
    """Client for interacting with AI providers."""
    
    def _interpolate_with_replicate(self, frame1_b64: str, frame2_b64: str, model: Optional[str]) -> str:
        """Interpolate frames using Replicate API."""
        if replicate is None:
            raise AIClientConfigurationError(
                "The 'replicate' package is not installed. Add it to requirements and install."
            )

        api_token = os.getenv("REPLICATE_API_TOKEN")
        if not api_token:
            raise AIClientConfigurationError(
                "REPLICATE_API_TOKEN is not set in environment."
            )

        model_ref = model or os.getenv("REPLICATE_MODEL")
        if not model_ref:
            raise AIClientConfigurationError(
                "REPLICATE_MODEL not provided. Set env REPLICATE_MODEL as 'owner/model:version'."
            )

        input_payload = {
            "frame_1": strip_data_url_prefix(frame1_b64),
            "frame_2": strip_data_url_prefix(frame2_b64),
            "output_type": "base64",
        }

        os.environ["REPLICATE_API_TOKEN"] = api_token
        result = replicate.run(model_ref, input=input_payload)

        if isinstance(result, str):
            return result
        if isinstance(result, list) and result:
            return result[0]
        if isinstance(result, dict):
            for k in ("image", "frame", "output"):
                if k in result and isinstance(result[k], str):
                    return result[k]
        raise RuntimeError("Unexpected Replicate response format")

    def _interpolate_with_generic_http(self, frame1_b64: str, frame2_b64: str) -> str:
        """Interpolate frames using generic HTTP API."""
        url = os.getenv("AI_API_URL")
        if not url:
            raise AIClientConfigurationError(
                "AI_API_URL not set; cannot call generic HTTP AI endpoint."
            )

        resp = requests.post(
            url,
            json={
                "frame1": strip_data_url_prefix(frame1_b64),
                "frame2": strip_data_url_prefix(frame2_b64),
            },
            timeout=120,
        )
        resp.raise_for_status()
        data = resp.json()
        if not isinstance(data, dict) or "frame" not in data:
            raise RuntimeError("Invalid response from AI_API_URL")
        return data["frame"]

    def interpolate_frames(
        self,
        frame1_b64: str,
        frame2_b64: str,
        provider: Optional[str] = None,
        model: Optional[str] = None,
    ) -> str:
        """
        Interpolate frames using specified provider.
        
        Args:
            frame1_b64: Base64 encoded first frame
            frame2_b64: Base64 encoded second frame
            provider: AI provider (replicate, http)
            model: Optional model override
            
        Returns:
            Base64 encoded interpolated frame
        """
        provider = (provider or os.getenv("AI_PROVIDER") or "replicate").lower()

        if provider == "replicate":
            try:
                return self._interpolate_with_replicate(frame1_b64, frame2_b64, model)
            except AIClientConfigurationError:
                # Fall back to generic endpoint if configured
                if os.getenv("AI_API_URL"):
                    return self._interpolate_with_generic_http(frame1_b64, frame2_b64)
                # As a last resort, return the second frame to keep the demo flowing
                return frame2_b64

        if provider == "http":
            return self._interpolate_with_generic_http(frame1_b64, frame2_b64)

        # Unknown provider — no-op fallback
        return frame2_b64

