import io
import logging
import time
import uuid

from core.config import Config
from fastapi import APIRouter, File, HTTPException, UploadFile, Depends, Request
from fastapi.responses import JSONRespons
from models.model_handler import ModelHandler
from PIL import Image

from api.schemas import HealthResponse, InfoResponse, PredictionResponse, PredictionRequest

logger = logging.getLogger(__name__)

# Initialize config and model
model_loader = None

class ModelAPI:
    """Main API application class"""

    def __init__(self, model_handler: ModelHandler, config: Config):
        """Initialize API with dependencies"""
        self.model_handler = model_handler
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


def get_model_api(request: Request):
    return request.app.state.model_api

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
def predict(file: UploadFile = File(...), api: ModelAPI = Depends(get_model_api)):
    return api.predict(file)

@router.get("/health", response_model=HealthResponse)
def health(api: ModelAPI = Depends(get_model_api)):
    return api.health()

@router.get("/infp", response_model=InfoResponse)
def info(api: ModelAPI = Depends(get_model_api)):
    return api.info()