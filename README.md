# Flipabackend (Flask MVC)

A lightweight Flask backend with MVC architecture that receives two frames, forwards them to an AI model (e.g., Replicate) to generate an interpolated frame, and returns the result as base64.

## Project Structure (MVC)

```
flipabackend/
├── app/
│   ├── __init__.py           # Flask app factory
│   ├── config.py              # Configuration classes
│   ├── errors.py              # Custom exceptions & error handlers
│   ├── models/                # Data models
│   │   ├── __init__.py
│   │   └── interpolate.py    # Request/Response models
│   ├── controllers/           # Route controllers (Blueprints)
│   │   ├── __init__.py        # Blueprint registration
│   │   ├── health_controller.py
│   │   └── animation_controller.py
│   ├── services/              # Business logic
│   │   ├── __init__.py
│   │   ├── animation_service.py
│   │   └── ai_client.py       # AI API client
│   └── utils/                 # Utility functions
│       ├── __init__.py
│       ├── image.py           # Image/base64 utilities
│       └── validation.py      # Request validation
├── app.py                     # Application entry point
├── requirements.txt
├── env.example
└── README.md
```

## Setup

1. Create and activate a virtual environment (recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Configure environment

- Copy `env.example` to `.env` (or export env vars in your shell)
- Set `REPLICATE_API_TOKEN` and `REPLICATE_MODEL` (format: `owner/model:version`)

```bash
cp env.example .env
```

4. Run the server

```bash
python3 app.py
```

The server listens on `http://0.0.0.0:8000` by default.

## API Endpoints

### Health Check
- `GET /health` → `{ "status": "ok", "service": "flipabackend" }`

### Animation APIs (v1)

#### Interpolate Frames
- `POST /api/v1/interpolate`
  - Body (JSON):
    ```json
    {
      "frame1": "<base64 or data URL>",
      "frame2": "<base64 or data URL>",
      "provider": "replicate",
      "model": "owner/model:version"
    }
    ```
  - Response (JSON):
    ```json
    {
      "frame": "<base64 image>",
      "success": true,
      "message": "Frame interpolated successfully"
    }
    ```

#### Batch Interpolate
- `POST /api/v1/frames/batch`
  - Body (JSON):
    ```json
    {
      "frames": ["<frame1>", "<frame2>", "<frame3>", ...],
      "provider": "replicate",
      "model": "owner/model:version"
    }
    ```
  - Response (JSON):
    ```json
    {
      "frames": ["<interpolated1>", "<interpolated2>", ...],
      "success": true,
      "count": 2
    }
    ```

## Adding New APIs

To add a new API endpoint:

1. **Create a Model** (in `app/models/`):
   ```python
   from dataclasses import dataclass
   
   @dataclass
   class MyRequest:
       field1: str
       field2: int
   ```

2. **Create a Service** (in `app/services/`):
   ```python
   class MyService:
       def process(self, data):
           # Business logic here
           return result
   ```

3. **Create a Controller** (in `app/controllers/`):
   ```python
   from flask import Blueprint, jsonify, request
   
   my_bp = Blueprint("my_api", __name__)
   
   @my_bp.route("/my-endpoint", methods=["POST"])
   def my_endpoint():
       # Handle request
       return jsonify({"result": "success"})
   ```

4. **Register Blueprint** (in `app/controllers/__init__.py`):
   ```python
   from app.controllers.my_controller import my_bp
   
   def register_blueprints(app):
       # ... existing blueprints
       app.register_blueprint(my_bp, url_prefix="/api/v1")
   ```

## MVC Architecture Benefits

- **Models**: Data structures for request/response validation
- **Views (Controllers)**: Handle HTTP requests/responses using Blueprints
- **Services**: Business logic separated from controllers
- **Utils**: Reusable utility functions
- **Config**: Centralized configuration management
- **Errors**: Custom exceptions and error handlers

## Configuration

Environment variables:
- `HOST`: Server host (default: `0.0.0.0`)
- `PORT`: Server port (default: `8000`)
- `FLASK_ENV`: Environment mode (`development`, `production`, `testing`)
- `FLASK_DEBUG`: Enable debug mode (`true`/`false`)
- `AI_PROVIDER`: AI provider (`replicate`, `http`)
- `REPLICATE_API_TOKEN`: Replicate API token
- `REPLICATE_MODEL`: Replicate model reference (`owner/model:version`)
- `AI_API_URL`: Generic HTTP AI API URL (optional)

## Deployment

- Suitable for Render/Railway. Use `python3 app.py` as start command.
- Expose `PORT` via env if your platform provides a port.
- Set `FLASK_ENV=production` for production deployment.
