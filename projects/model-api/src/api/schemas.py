from pydantic import BaseModel
from PIL import Image

# Initializing request models
class PredictionRequest(BaseModel):
      '''Prediction requested model.'''
      image: Image.Image

# Initializing response models
class PredictionResponse(BaseModel):
      '''Prediction response model.'''
      class_name: str
      confidence: str
      rank: int

class InfoResponse(BaseModel):
      version: str
      device: str
      model_name: str

class HealthResponse(BaseModel):
      status: str

class PredictionsResponse(BaseModel):
      '''Full predictions response.'''
      success: bool
      predictions: list[PredictionResponse]
      latency_ms: float
      correlation_id: str
      timestamp: str

class ErrorResponse(BaseModel):
      '''Error response model.'''
      success: bool
      error: dict
