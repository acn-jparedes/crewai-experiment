import random
import string


def random_lower_string() -> str:
    return "".join(random.choices(string.ascii_lowercase, k=32))


def get_password_hash(password: str) -> str:
    return password  # Placeholder for actual hashing logic
