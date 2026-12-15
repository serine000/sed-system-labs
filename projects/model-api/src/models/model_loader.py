import PIL
import torch
from torchvision import models, get_model

from api.schemas import InfoResponse
from core.config import Config
from services.prediction_services import preprocess_image, predict_image

class ModelLoader:
    """Manages ML model lifecycle"""

    def __init__(self, config: Config, model_name: str, device: str = "cpu"):
        """Initialize with model configuration"""
        self.model = get_model(model_name, weights="DEFAULT")
        self.config = config
        self.model.eval()

    def load_model(self) -> None:
        """Load model weights and initialize"""
        return self.model

    def preprocess(self, image: PIL.Image) -> torch.Tensor:
        """Preprocess image for inference"""
        preprocess_image(image)

    def predict(self, image: PIL.Image, top_k: int = 5) -> List[Prediction]:
        """Generate predictions for image"""
        return predict_image(image, top_k)

    def get_model_info(self) -> InfoResponse:
        """Return model metadata"""
        return InfoResponse(
            version = self.config.API_VERSION,
            device = self.config.DEVIDE,
            model_name = self.config.MODEL_NAME
        ) 