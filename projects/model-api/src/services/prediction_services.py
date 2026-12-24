import io

import torch
from fastapi import HTTPException
from PIL import Image, UnidentifierImageError



def preprocess_image():
    pass

def predict_image(image, model):
    with torch.no_grad():
        output = model(image)
    predicted_class = torch.argmax(output[0].item())
    return predicted_classs