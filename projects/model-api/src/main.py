from api.routes import create_router
from fastapi import FastAPI
from contextlib import asynccontextmanager
from models.model_loader import ModelLoader
from core.config import Config
from api.routes import ModelAPI

@asynccontextmanager
async def lifespan(app: FastAPI):
    config = Config()
    model_loader = ModelLoader(config)
    api = ModelAPI(model_loader, config)
    app.include_router(router = create_router(api))
    yield


app = FastAPI(
    title = "ML Prediction API",
    version = "1.0.0",
    lifespan = lifespan
)
