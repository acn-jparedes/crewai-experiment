# FastAPI Application

## Overview

This is a FastAPI application with CRUD operations for managing items.

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic
- SQLAlchemy

## Installation

1. Install the required packages:
    ```bash
    pip install -r requirements.txt
    ```

2. Create a `.env` file based on `.env.example` and configure your database URL.

## Running the Application

1. Start the application:
    ```bash
    uvicorn main:app --reload
    ```

2. Access the application at `http://127.0.0.1:8000`.

## Testing

1. Install the testing requirements:
    ```bash
    pip install -r requirements-test.txt
    ```

2. Run the tests:
    ```bash
    pytest
    ```

## API Endpoints

- **POST /items/**: Create a new item.
- **GET /items/**: Retrieve a list of items.
- **GET /items/{item_id}**: Retrieve an item by its ID.
- **PUT /items/{item_id}**: Update an item by its ID.
- **DELETE /items/{item_id}**: Delete an item by its ID.
- **GET /health**: Perform a health check of the application.

## Models

- **Item**: Represents an item with attributes `id`, `name`, `description`, `price`, and `tax`.

## Schemas

- **ItemBase**: Base schema for item attributes.
- **ItemCreate**: Schema for creating a new item.
- **ItemUpdate**: Schema for updating an item.
- **Item**: Schema for representing an item.
- **HealthCheck**: Schema for health check response.

## Database

- Uses SQLite for simplicity. For production, consider using PostgreSQL or another robust database.

## Dependencies

- **database**: Manages database connection and session.
- **models**: Defines database models.
- **schemas**: Defines Pydantic schemas for data validation.
- **crud**: Contains CRUD operations for database interactions.

## Contribution

Feel free to contribute to this project by submitting issues or pull requests.

## License

This project is licensed under the MIT License.