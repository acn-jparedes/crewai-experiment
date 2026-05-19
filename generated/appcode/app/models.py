from pydantic import BaseModel


class User(BaseModel):
    id: int
    username: str
    email: str


class Item(BaseModel):
    id: int
    name: str
    description: str
    price: float
