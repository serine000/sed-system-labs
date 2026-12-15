from contextlib import asynccontextmanager
import logging

from api.routes import ModelAPI, router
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
    app.state.model_api = ModelAPI(model_loader, config)
    app.include_router(router = router)
    yield


app = FastAPI(
    title = "ML Prediction API",
    version = config.API_VERSION,
    lifespan = lifespan
)
