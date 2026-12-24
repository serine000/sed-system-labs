import PIL

from services.prediction_services import preprocess_image


class ImageHandler:
    """Class for handling image and their processing."""

    def preprocess(image: PIL.Image):
        """Preprocess image for inference"""
        preprocess_image(image)