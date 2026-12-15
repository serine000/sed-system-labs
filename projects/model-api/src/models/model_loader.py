import PIL
import torch
from torchvision import models, get_model

from services.prediction_services import preprocess

class ModelLoader:
    """Manages ML model lifecycle"""

    def __init__(self, model_name: str, device: str = "cpu"):
        """Initialize with model configuration"""
        self.model = get_model(model_name, weights="DEFAULT")
        self.model.eval()

    def load_model(self) -> None:
        """Load model weights and initialize"""
        return self.model

    def preprocess(self, image: PIL.Image) -> torch.Tensor:
        """Preprocess image for inference"""
        preprocess(image)

    def predict(self, image: PIL.Image, top_k: int = 5) -> List[Prediction]:
        """Generate predictions for image"""
        with torch.no_grad():
            pred = self.model(image)
            return pred

    def get_model_info(self) -> ModelInfo:
        """Return model metadata"""