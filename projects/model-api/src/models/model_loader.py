import PIL
import torch

class ModelLoader:
    """Manages ML model lifecycle"""

    def __init__(self, model_name: str, device: str = "cpu"):
        """Initialize with model configuration"""

    def load_model(self) -> None:
        """Load model weights and initialize"""

    def preprocess(self, image: PIL.Image) -> torch.Tensor:
        """Preprocess image for inference"""

    def predict(self, image: PIL.Image, top_k: int = 5) -> List[Prediction]:
        """Generate predictions for image"""

    def get_model_info(self) -> ModelInfo:
        """Return model metadata"""