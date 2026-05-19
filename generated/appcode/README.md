# User Management System

## Overview
This is a FastAPI application for managing user accounts. It includes user registration, login, and CRUD operations for user data.

## API Endpoints

### User Management
- **POST /users/** - Create a new user.
- **GET /users/** - Retrieve a list of users.
- **GET /users/{user_id}** - Retrieve a user by ID.

### Authentication
- **POST /auth/token** - Authenticate a user and obtain an access token.

## Running the Application

### Prerequisites
- Python 3.8+
- PostgreSQL (for production)

### Installation
1. Create a virtual environment and activate it.
2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

### Running Locally
uvicorn src.main:app --reload
### Environment Variables
Create a `.env` file based on the `.env.example` file.

## Database Migrations
To create the database schema, run the following command:
alembic init alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head