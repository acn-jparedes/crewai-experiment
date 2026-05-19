from app.models import User


def test_user_model():
    user = User(id=1, name="Test User", email="test@example.com")
    assert user.id == 1
    assert user.name == "Test User"
    assert user.email == "test@example.com"
