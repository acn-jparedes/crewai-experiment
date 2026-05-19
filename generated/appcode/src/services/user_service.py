from sqlalchemy.orm import Session
from src.models.user_model import User
from src.schemas.user_schema import UserCreate, UserOut
from src.config.database import get_db
from fastapi.security import get_password_hash


def create_user(user: UserCreate, db: Session) -> UserOut:
    hashed_password = get_password_hash(user.password)
    db_user = User(
        username=user.username, email=user.email, hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return UserOut.from_orm(db_user)


def get_user(user_id: int, db: Session) -> Optional[UserOut]:
    user = db.query(User).filter(User.id == user_id).first()
    if user:
        return UserOut.from_orm(user)


def get_users(db: Session, skip: int = 0, limit: int = 10) -> list[UserOut]:
    users = db.query(User).offset(skip).limit(limit).all()
    return [UserOut.from_orm(user) for user in users]
