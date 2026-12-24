import io

import PIL
import torch
from api.schemas import InfoResponse
from core.config import Config
from fastapi import HTTPException
from PIL import Image, UnidentifierImageError
from services.prediction_services import predict_image, preprocess_image
from torchvision import get_model, models


class ModelLoader:
    """Manages ML model lifecycle"""

    def __init__(self, config: Config, model_name: str, device: str = "cpu"):
        """Initialize with model configuration"""
        self.config = config
        torch.hub.set_dir(self.config.MODEL_PATH)
        self.model = get_model(model_name, weights="DEFAULT")
        self.model.eval()

    def load_model(self) -> None:
        """Load model weights and initialize"""
        return self.model

    def preprocess(self, image: PIL.Image) -> torch.Tensor:
        """Preprocess image for inference"""
        preprocess_image(image)

    def predict(self, image: PIL.Image) -> List[Prediction]:
        """Generate predictions for image"""
        if not HTTPException.content_type or not HTTPException.content_type.startswith("image/"):
            raise HTTPException(status_code=415, detail="File ust be an image")
        
        try:
            image = Image.open(io.BytesIO(image.file.read())).convert("RGB").unsqueeze(0)
        except UnidentifierImageError:
            raise HTTPException(status_code=400, detail="Could not decode image")
        return predict_image(image, self.model)

    def get_model_info(self) -> InfoResponse:
        """Return model metadata"""
        return InfoResponse(
            version = self.config.API_VERSION,
            device = self.config.DEVIDE,
            model_name = self.config.MODEL_NAME
        ) 