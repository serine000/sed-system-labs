import io
import logging
import time
import uuid

from config import Config
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import JSONResponse
from model_loader import ModelLoader
from PIL import Image


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize config and model
config = Config()
model_loader = None

class ModelAPI:
    """Main API application class"""

    def __init__(self, model_loader: ModelLoader, config: Config):
        """Initialize API with dependencies"""

    def predict(self, request) -> Response:
        """Handle /predict endpoint"""

    def health(self, request) -> Response:
            """Handle /health endpoint"""

    def info(self, request) -> Response:
            """Handle /info endpoint"""