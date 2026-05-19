from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

# Import necessary modules
import models
import database
import crud
import schemas

# Create the FastAPI application instance
app = FastAPI()


# Database initialization
@app.on_event("startup")
async def startup():
    """Initialize the database connection when the application starts."""
    await database.init_db()


# Health check endpoint
@app.get("/health", response_model=schemas.HealthCheck)
async def health_check() -> schemas.HealthCheck:
    """
    Perform a health check of the application.

    Returns:
        HealthCheck: A model indicating the health status of the application.
    """
    return schemas.HealthCheck(status="healthy")


# Example endpoint to demonstrate CRUD operations
@app.post("/items/", response_model=schemas.Item)
async def create_item(item: schemas.ItemCreate):
    """
    Create a new item.

    Args:
        item (schemas.ItemCreate): The item to create.

    Returns:
        schemas.Item: The created item.
    """
    return await crud.create_item(item)


@app.get("/items/", response_model=List[schemas.Item])
async def read_items(skip: int = 0, limit: int = 10):
    """
    Retrieve a list of items.

    Args:
        skip (int): Number of items to skip.
        limit (int): Number of items to return.

    Returns:
        List[schemas.Item]: A list of items.
    """
    return await crud.get_items(skip=skip, limit=limit)


@app.get("/items/{item_id}", response_model=schemas.Item)
async def read_item(item_id: int):
    """
    Retrieve an item by its ID.

    Args:
        item_id (int): The ID of the item to retrieve.

    Returns:
        schemas.Item: The retrieved item.
    """
    return await crud.get_item(item_id)


@app.put("/items/{item_id}", response_model=schemas.Item)
async def update_item(item_id: int, item: schemas.ItemUpdate):
    """
    Update an item by its ID.

    Args:
        item_id (int): The ID of the item to update.
        item (schemas.ItemUpdate): The updated item data.

    Returns:
        schemas.Item: The updated item.
    """
    return await crud.update_item(item_id, item)


@app.delete("/items/{item_id}", response_model=schemas.Item)
async def delete_item(item_id: int):
    """
    Delete an item by its ID.

    Args:
        item_id (int): The ID of the item to delete.

    Returns:
        schemas.Item: The deleted item.
    """
    return await crud.delete_item(item_id)


# Dependency to get DB session
from sqlalchemy.orm import Session


def get_db():
    """Dependency to provide a database session."""
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()
