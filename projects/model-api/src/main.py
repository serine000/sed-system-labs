from contextlib import asynccontextmanager
import logging

from api.routes import ModelAPI, create_router
from core.config import get_config
from fastapi import FastAPI
from models.model_loader import ModelLoader

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

config = get_config()

@asynccontextmanager
async def lifespan(app: FastAPI):
    model_loader = ModelLoader(config)
    api = ModelAPI(model_loader, config)
    app.include_router(router = create_router(api))
    yield


app = FastAPI(
    title = "ML Prediction API",
    version = config.API_VERSION,
    lifespan = lifespan
)
