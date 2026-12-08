from config import Config
from model_loader import ModelLoader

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