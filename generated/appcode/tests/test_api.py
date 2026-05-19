import pytest
from httpx import AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_create_user_api(client: AsyncClient):
    user_data = {
        "email": "test@example.com",
        "full_name": "Test User",
        "password": "secret",
    }
    response = await client.post("/users/", json=user_data)
    assert response.status_code == 200
    assert response.json()["email"] == user_data["email"]
    assert response.json()["full_name"] == user_data["full_name"]


@pytest.mark.asyncio
async def test_create_user_api_email_already_registered(client: AsyncClient):
    user_data = {
        "email": "test@example.com",
        "full_name": "Test User",
        "password": "secret",
    }
    await client.post("/users/", json=user_data)
    response = await client.post("/users/", json=user_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "Email already registered"


@pytest.mark.asyncio
async def test_get_users_api(client: AsyncClient):
    user_data_1 = {
        "email": "test1@example.com",
        "full_name": "Test User 1",
        "password": "secret",
    }
    user_data_2 = {
        "email": "test2@example.com",
        "full_name": "Test User 2",
        "password": "secret",
    }
    await client.post("/users/", json=user_data_1)
    await client.post("/users/", json=user_data_2)
    response = await client.get("/users/")
    assert response.status_code == 200
    assert len(response.json()) == 2


@pytest.mark.asyncio
async def test_get_user_api(client: AsyncClient):
    user_data = {
        "email": "test@example.com",
        "full_name": "Test User",
        "password": "secret",
    }
    create_response = await client.post("/users/", json=user_data)
    user_id = create_response.json()["id"]
    response = await client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["email"] == user_data["email"]
    assert response.json()["full_name"] == user_data["full_name"]


@pytest.mark.asyncio
async def test_get_user_api_not_found(client: AsyncClient):
    response = await client.get("/users/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


@pytest.mark.asyncio
async def test_update_user_api(client: AsyncClient):
    user_data = {
        "email": "test@example.com",
        "full_name": "Test User",
        "password": "secret",
    }
    create_response = await client.post("/users/", json=user_data)
    user_id = create_response.json()["id"]
    update_data = {"email": "updated@example.com", "full_name": "Updated User"}
    response = await client.put(f"/users/{user_id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["email"] == update_data["email"]
    assert response.json()["full_name"] == update_data["full_name"]


@pytest.mark.asyncio
async def test_update_user_api_not_found(client: AsyncClient):
    update_data = {"email": "updated@example.com", "full_name": "Updated User"}
    response = await client.put("/users/999", json=update_data)
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


@pytest.mark.asyncio
async def test_delete_user_api(client: AsyncClient):
    user_data = {
        "email": "test@example.com",
        "full_name": "Test User",
        "password": "secret",
    }
    create_response = await client.post("/users/", json=user_data)
    user_id = create_response.json()["id"]
    response = await client.delete(f"/users/{user_id}")
    assert response.status_code == 204


@pytest.mark.asyncio
async def test_delete_user_api_not_found(client: AsyncClient):
    response = await client.delete("/users/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"
