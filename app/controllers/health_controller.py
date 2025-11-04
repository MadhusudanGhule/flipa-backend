"""Health check controller."""
from flask import Blueprint, jsonify


health_bp = Blueprint("health", __name__)
serverstart_bp= Blueprint("serverstart",__name__)

@health_bp.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "ok", "service": "flipabackend"})


@serverstart_bp.route("/", methods=["GET"])
def health_check():
    """server start."""
    return jsonify({"status": "ok", "service": "server start"})


@serverstart_bp.route("/api", methods=["GET"])
def health_check():
    """server start api."""
    return jsonify({"status": "ok", "service": "server start api"})


