from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_read_user():
    response = client.get("/users/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Test User",
        "email": "test@example.com",
    }


def test_read_user_not_found():
    response = client.get("/users/999")
    assert response.status_code == 404
