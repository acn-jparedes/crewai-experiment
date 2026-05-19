from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Item
from crud import create_item, get_item, update_item, delete_item


def test_create_item():
    db = SessionLocal()
    item = create_item(
        db,
        {"name": "Test Item", "description": "A test item", "price": 10.0, "tax": 1.0},
    )
    assert item.name == "Test Item"


def test_get_item():
    db = SessionLocal()
    item = get_item(db, 1)
    assert item.name == "Test Item"


def test_update_item():
    db = SessionLocal()
    updated_item = update_item(
        db,
        1,
        {
            "name": "Updated Item",
            "description": "An updated item",
            "price": 20.0,
            "tax": 2.0,
        },
    )
    assert updated_item.name == "Updated Item"


def test_delete_item():
    db = SessionLocal()
    deleted_item = delete_item(db, 1)
    assert deleted_item.name == "Updated Item"
