import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "my_super_secret_key_123")
    DEBUG = os.getenv("DEBUG", True)
