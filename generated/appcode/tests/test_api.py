from fastapi import status
from app.models import User, Item


def test_read_user(test_client):
    response = test_client.get("/users/1")
    assert response.status_code == status.HTTP_200_OK
    assert (
        response.json()
        == User(id=1, username="testuser", email="test@example.com").dict()
    )


def test_read_item(test_client):
    response = test_client.get("/items/1")
    assert response.status_code == status.HTTP_200_OK
    assert (
        response.json()
        == Item(id=1, name="testitem", description="A test item", price=10.0).dict()
    )
