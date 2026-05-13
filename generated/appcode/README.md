# Flask REST API with PostgreSQL on AWS

## Overview

This is a Flask REST API application with PostgreSQL database integration, designed to be deployed on AWS using Docker, ECR, Fargate, ECS, Terraform, GitHub Actions, and CloudWatch.

## Installation

1. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

2. Set up environment variables in a `.env` file based on `.env.example`.

## Running the Application

1. Start the application:
    ```bash
    uvicorn src.main:app --reload
    ```

## API Endpoints

- **GET /health**: Health check endpoint.
- **POST /auth/token**: Authenticate user and get token.
- **POST /users/**: Create a new user.
- **GET /users/{user_id}**: Get user details by ID.

## Database

The application uses a SQLite database for development. For production, configure the database URL in `src/config.py`.

## Configuration

Configuration settings are managed in `src/config.py` and can be overridden using environment variables.

This completes the full source code for the Flask application with the specified requirements.