import os
from pydantic import BaseSettings


class Settings(BaseSettings):
    app_name: str = "User Management System"
    database_url: str = "sqlite:///./test.db"
    secret_key: str = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
    access_token_expire_minutes: int = 30

    class Config:
        env_file = ".env"


settings = Settings()
