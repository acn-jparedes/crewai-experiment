import os
from pydantic import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "MyApp"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "default_secret_key")
    DEBUG: bool = os.getenv("DEBUG", False)


settings = Settings()
