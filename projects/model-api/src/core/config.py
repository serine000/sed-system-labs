"""Configuration file"""

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Config(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # Model settings
    MODEL_NAME: str
    MODEL_SIZE: int
    MODEL_PATH: str
    DEVICE: str

    # Logging
    DEBUG: str
    LOG_LEVEL: str
    LOG_FORMAT: str

    # API settings
    API_VERSION: str
    API_PORT: int = 5000
    API_SSH_PORT: int = 22


@lru_cache
def get_config() -> Config:
    """Build the config once and reuse it."""
    return Config()