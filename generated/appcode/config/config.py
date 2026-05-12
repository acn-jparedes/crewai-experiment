import os
from pydantic import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "MyApp"
    VERSION: str = "1.0.0"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "mysecretkey")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    BACKEND_CORS_ORIGINS: list = ["*"]

    class Config:
        case_sensitive = True


settings = Settings()
