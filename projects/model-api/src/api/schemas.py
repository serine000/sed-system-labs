from pydantic import BaseModel


# Initialize response models
class PredictionResponse(BaseModel):
      '''Prediction response mode.'''
      class_name: str
      confidence: str
      rank: int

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
