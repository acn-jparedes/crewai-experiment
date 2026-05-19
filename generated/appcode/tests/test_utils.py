import pytest
from app.utils import random_lower_string, get_password_hash


def test_random_lower_string():
    result = random_lower_string()
    assert all(c.islower() for c in result)
    assert len(result) == 32


def test_get_password_hash():
    password = "secret"
    hashed_password = get_password_hash(password)
    assert hashed_password == password  # Placeholder for actual hashing logic
