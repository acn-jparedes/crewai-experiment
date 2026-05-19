from fastapi import APIRouter
from .models import User

router = APIRouter()


@router.get("/users/{user_id}", response_model=User)
async def read_user(user_id: int):
    # Dummy implementation
    return User(id=user_id, name="Test User", email="test@example.com")
