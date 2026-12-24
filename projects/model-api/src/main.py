import logging
from contextlib import asynccontextmanager

from api.routes import ModelAPI, router
from core.config import get_config
from fastapi import FastAPI
from models.model_handler import ModelHandler

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.get_logger(__name__)

config = get_config()

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Loading model on %s...", config.DEVICE)
    model_handler = ModelHandler(config)
    app.state.model_api = ModelAPI(model_handler, config)
    logger.info("Model ready")
    yield
    logger.info("Shutting down")


app = FastAPI(
    title = "ML Prediction API",
    version = config.API_VERSION,
    lifespan = lifespan
)
app.include_router(router = router)

