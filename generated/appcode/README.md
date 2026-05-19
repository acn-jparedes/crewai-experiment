# User Management System

## Description
This is a FastAPI application for managing users. It provides CRUD operations for users and includes JWT authentication.

## Installation
1. Clone the repository.
2. Install dependencies:
    ```sh
    pip install -r requirements.txt
    ```
3. Create a `.env` file based on `.env.example` and update with your configuration.

## Running the Application
1. Start the application:
    ```sh
    uvicorn main:app --reload
    ```

## API Endpoints
- **GET /**: Welcome message
- **GET /health**: Health check
- **POST /users/**: Create a new user
- **GET /users/**: Get all users
- **GET /users/{user_id}**: Get a user by ID
- **PUT /users/{user_id}**: Update a user
- **DELETE /users/{user_id}**: Delete a user

## Testing
Run tests with:
pytest