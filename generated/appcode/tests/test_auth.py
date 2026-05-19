import pytest
from app.auth import create_access_token, verify_token
from app.schemas import TokenData
from app.config import settings
from jose import JWTError
from datetime import timedelta


def test_create_access_token():
    data = {"sub": "test@example.com"}
    expires_delta = timedelta(minutes=15)
    token = create_access_token(data, expires_delta)
    assert token is not None


def test_verify_token():
    data = {"sub": "test@example.com"}
    expires_delta = timedelta(minutes=15)
    token = create_access_token(data, expires_delta)
    token_data = verify_token(token, JWTError("Credentials exception"))
    assert isinstance(token_data, TokenData)
    assert token_data.email == data["sub"]
