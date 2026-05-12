# MyApp

## Overview
MyApp is a FastAPI microservice designed to be scalable, secure, and performant. This project leverages AWS services and follows best practices in cloud architecture, microservices, and DevOps.

## Installation

1. Clone the repository.
2. Create a virtual environment and activate it.
3. Install the dependencies:
   ```sh
   pip install -r requirements.txt
   ```

4. Create a `.env` file based on `.env.example`.

## Running the Application

To run the application, use the following command:

uvicorn src.main:app --reload
## API Documentation

You can access the API documentation at:

http://localhost:8000/docs

## Endpoints

- **POST /users/**
  Create a new user.

- **GET /users/me**
  Get the current user.