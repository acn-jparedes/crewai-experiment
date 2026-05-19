from database import SessionLocal
from models import Item


def test_create_item_model():
    db = SessionLocal()
    item = Item(name="Test Item", description="A test item", price=10.0, tax=1.0)
    db.add(item)
    db.commit()
    db.refresh(item)
    assert item.id is not None
    assert item.name == "Test Item"
