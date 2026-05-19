from app.utils import get_environment_variable


def test_get_environment_variable():
    assert get_environment_variable("TEST_KEY") == "default_value"
