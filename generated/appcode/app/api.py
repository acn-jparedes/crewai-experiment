from fastapi import APIRouter
from .models import User, Item

router = APIRouter()


@router.get("/users/{user_id}", response_model=User)
async def read_user(user_id: int):
    # Dummy data
    return User(id=user_id, username="testuser", email="test@example.com")


@router.get("/items/{item_id}", response_model=Item)
async def read_item(item_id: int):
    # Dummy data
    return Item(id=item_id, name="testitem", description="A test item", price=10.0)
