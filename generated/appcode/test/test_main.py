from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_item():
    response = client.post(
        "/items/",
        json={
            "name": "Test Item",
            "description": "A test item",
            "price": 10.0,
            "tax": 1.0,
        },
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Test Item"


def test_read_items():
    response = client.get("/items/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_read_item():
    response = client.get("/items/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Test Item"


def test_update_item():
    response = client.put(
        "/items/1",
        json={
            "name": "Updated Item",
            "description": "An updated item",
            "price": 20.0,
            "tax": 2.0,
        },
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Item"


def test_delete_item():
    response = client.delete("/items/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Item"
