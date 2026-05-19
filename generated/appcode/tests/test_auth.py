from app.auth import authenticate_user


def test_authenticate_user_success():
    assert authenticate_user("testuser", "testpassword") == True


def test_authenticate_user_failure():
    assert authenticate_user("wronguser", "wrongpassword") == False
