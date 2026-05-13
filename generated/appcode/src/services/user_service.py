from sqlalchemy.orm import Session
from src.models import User
from src.schemas import UserCreate, UserOut
from src.utils import get_password_hash, verify_password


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
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user is None:
        return None
    return UserOut.from_orm(db_user)
