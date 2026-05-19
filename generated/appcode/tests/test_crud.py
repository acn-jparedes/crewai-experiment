import pytest
from sqlalchemy.orm import Session
from app import crud, schemas, models
from app.database import SessionLocal, engine


def test_get_user(test_db: Session):
    user_in = schemas.UserCreate(
        email="test@example.com", full_name="Test User", password="secret"
    )
    user = crud.create_user(db=test_db, user=user_in)
    db_user = crud.get_user(db=test_db, user_id=user.id)
    assert db_user.email == user_in.email
    assert db_user.full_name == user_in.full_name


def test_get_user_by_email(test_db: Session):
    user_in = schemas.UserCreate(
        email="test@example.com", full_name="Test User", password="secret"
    )
    user = crud.create_user(db=test_db, user=user_in)
    db_user = crud.get_user_by_email(db=test_db, email="test@example.com")
    assert db_user.email == user_in.email
    assert db_user.full_name == user_in.full_name


def test_get_users(test_db: Session):
    user_in_1 = schemas.UserCreate(
        email="test1@example.com", full_name="Test User 1", password="secret"
    )
    user_in_2 = schemas.UserCreate(
        email="test2@example.com", full_name="Test User 2", password="secret"
    )
    crud.create_user(db=test_db, user=user_in_1)
    crud.create_user(db=test_db, user=user_in_2)
    users = crud.get_users(db=test_db, skip=0, limit=10)
    assert len(users) == 2


def test_update_user(test_db: Session):
    user_in = schemas.UserCreate(
        email="test@example.com", full_name="Test User", password="secret"
    )
    user = crud.create_user(db=test_db, user=user_in)
    user_update = schemas.UserUpdate(
        email="updated@example.com", full_name="Updated User"
    )
    updated_user = crud.update_user(db=test_db, user_id=user.id, user=user_update)
    assert updated_user.email == "updated@example.com"
    assert updated_user.full_name == "Updated User"


def test_delete_user(test_db: Session):
    user_in = schemas.UserCreate(
        email="test@example.com", full_name="Test User", password="secret"
    )
    user = crud.create_user(db=test_db, user=user_in)
    crud.delete_user(db=test_db, user_id=user.id)
    deleted_user = crud.get_user(db=test_db, user_id=user.id)
    assert deleted_user is None
