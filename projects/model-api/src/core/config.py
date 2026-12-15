"""Configuration file"""

class Config:
    # Model settings
    MODEL_SIZE: int
    MODEL_PATH: str
    DEVICE: str

    # Logging
    LOG_LEVEL: str
    LOG_FORMAT: str

    # API settings
    API_VERSION: str
    API_PORT: int
    API_SSH_PORT: int