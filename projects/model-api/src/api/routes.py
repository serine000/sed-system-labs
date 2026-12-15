import io
import logging
import time
import uuid

from core.config import Config
from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import JSONResponse
from models.model_loader import ModelLoader
from PIL import Image

from api.schemas import HealthResponse, InfoResponse, PredictionResponse, PredictionRequest

logger = logging.getLogger(__name__)

# Initialize config and model
model_loader = None

class ModelAPI:
    """Main API application class"""

    def __init__(self, model_loader: ModelLoader, config: Config):
        """Initialize API with dependencies"""
        self.model_loader = model_loader
        self.config = config

    def predict(self, request: PredictionRequest) -> PredictionResponse:
        """Handle /predict endpoint."""
        self.model_loader.predict(request.image)

    def health(self) -> HealthResponse:
        """Handle /health endpoint."""
        return HealthResponse(status="ok")

    def info(self) -> InfoResponse:
        """Return endpoint info."""
        return self.model_loader.get_model_info()

def create_router(api: ModelAPI) -> APIRouter:
    router = APIRouter()
    router.add_api_route("/predict", api.predict, methods=["POST"], response_model=PredictionResponse)
    router.add_api_route("/health", api.health, methods=["GET"], response_model=HealthResponse)
    router.add_api_route("/info", api.info, methods=["GET"], response_model=InfoResponse)

    return router
    
      