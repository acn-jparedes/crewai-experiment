from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from src.services.user_service import create_user, get_user, get_users
from src.schemas.user_schema import UserCreate, UserOut
from src.config.database import get_db

router = APIRouter()


@router.post("/", response_model=UserOut)
def create_new_user(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(user=user, db=db)


@router.get("/", response_model=list[UserOut])
def read_users(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    users = get_users(db, skip=skip, limit=limit)
    return users


@router.get("/{user_id}", response_model=UserOut)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = get_user(user_id=user_id, db=db)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
