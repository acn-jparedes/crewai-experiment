from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import Base, SessionLocal


def test_database_connection():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    SessionTesting = sessionmaker(bind=engine)
    db = SessionTesting()
    assert db is not None
