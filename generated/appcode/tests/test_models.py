import pytest
from app import models, schemas
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine


def test_user_model(test_db: Session):
    user = models.User(
        email="test@example.com",
        hashed_password="hashed_password",
        full_name="Test User",
    )
    test_db.add(user)
    test_db.commit()
    test_db.refresh(user)
    assert user.email == "test@example.com"
    assert user.full_name == "Test User"
