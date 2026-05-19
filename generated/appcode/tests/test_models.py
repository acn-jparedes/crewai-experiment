from app.models import User, Item


def test_user_model():
    user = User(id=1, username="testuser", email="test@example.com")
    assert user.id == 1
    assert user.username == "testuser"
    assert user.email == "test@example.com"


def test_item_model():
    item = Item(id=1, name="testitem", description="A test item", price=10.0)
    assert item.id == 1
    assert item.name == "testitem"
    assert item.description == "A test item"
    assert item.price == 10.0
