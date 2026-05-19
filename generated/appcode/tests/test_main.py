import pytest
from sqlalchemy.orm import Session
from app import crud, schemas, models
from app.main import app


def test_create_user(test_db: Session):
    user_in = schemas.UserCreate(
        email="test@example.com", full_name="Test User", password="secret"
    )
    user = crud.create_user(db=test_db, user=user_in)
    assert user.email == user_in.email
    assert user.full_name == user_in.full_name


@pytest.mark.asyncio
async def test_read_main(client: AsyncClient):
    response = await client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the User Management System"}


@pytest.mark.asyncio
async def test_health_check(client: AsyncClient):
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
