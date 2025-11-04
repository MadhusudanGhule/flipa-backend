"""Animation frame interpolation controller."""
from flask import Blueprint, jsonify, request
from typing import Optional

from app.models.interpolate import InterpolateRequest, InterpolateResponse
from app.services.animation_service import AnimationService
from app.utils.validation import validate_interpolate_request
from app.errors import ValidationError, ServiceError


animation_bp = Blueprint("animation", __name__)


@animation_bp.route("/interpolate", methods=["POST"])
def interpolate_frames():
    """Generate interpolated frame between two input frames."""
    try:
        # Get payload from request
        payload = request.get_json(silent=True) or {}
        
        # Support multipart form-data fallback
        if not payload and request.content_type and "multipart/form-data" in request.content_type:
            payload = {
                "frame1": request.form.get("frame1"),
                "frame2": request.form.get("frame2"),
                "provider": request.form.get("provider"),
                "model": request.form.get("model"),
            }
        
        # Create request model
        request_model = InterpolateRequest.from_dict(payload)
        
        # Validate request
        validate_interpolate_request(request_model)
        
        # Call service to interpolate
        animation_service = AnimationService()
        generated_frame = animation_service.interpolate(
            frame1_b64=request_model.frame1,
            frame2_b64=request_model.frame2,
            provider=request_model.provider,
            model=request_model.model,
        )
        
        # Create response
        response = InterpolateResponse(
            frame=generated_frame,
            success=True,
            message="Frame interpolated successfully",
        )
        
        return jsonify(response.to_dict()), 200
        
    except ValidationError as ve:
        return jsonify({"error": str(ve), "success": False}), 400
    except ServiceError as se:
        return jsonify({"error": str(se), "success": False}), 500
    except Exception as ex:
        return jsonify({"error": "Interpolation failed", "detail": str(ex), "success": False}), 500


@animation_bp.route("/frames/batch", methods=["POST"])
def batch_interpolate():
    """Batch interpolate multiple frame pairs."""
    try:
        payload = request.get_json(silent=True) or {}
        frames_list = payload.get("frames", [])
        
        if not frames_list or len(frames_list) < 2:
            raise ValidationError("At least 2 frames required for batch interpolation")
        
        animation_service = AnimationService()
        results = []
        
        for i in range(len(frames_list) - 1):
            frame1 = frames_list[i]
            frame2 = frames_list[i + 1]
            
            # Validate frames
            validate_interpolate_request(InterpolateRequest(frame1=frame1, frame2=frame2))
            
            # Interpolate
            interpolated = animation_service.interpolate(
                frame1_b64=frame1,
                frame2_b64=frame2,
                provider=payload.get("provider"),
                model=payload.get("model"),
            )
            results.append(interpolated)
        
        return jsonify({
            "frames": results,
            "success": True,
            "count": len(results),
        }), 200
        
    except ValidationError as ve:
        return jsonify({"error": str(ve), "success": False}), 400
    except ServiceError as se:
        return jsonify({"error": str(se), "success": False}), 500
    except Exception as ex:
        return jsonify({"error": "Batch interpolation failed", "detail": str(ex), "success": False}), 500

