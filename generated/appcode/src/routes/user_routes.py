from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from src.db import get_db
from src.models import User
from src.schemas import UserCreate, UserOut
from src.services import user_service

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", response_model=UserOut)
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return user_service.create_user(user, db)


@router.get("/{user_id}", response_model=UserOut)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_service.get_user(user_id, db)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
