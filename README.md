# Secure TODO API

A robust RESTful API for managing TODO items, built with **FastAPI**, **PostgreSQL**, and **SQLAlchemy**.

## Tech Stack
- **Framework**: FastAPI
- **Database**: PostgreSQL (Async)
- **ORM**: SQLAlchemy
- **Authentication**: JWT (JSON Web Tokens)
- **Validation**: Pydantic
- **Migrations**: Alembic

## Getting Started

### Environment Variables
Create a `.env` file in the root directory:
```
PROJECT_NAME="Secure TODO API"
SECRET_KEY="supersecretkeyshouldbechangedinprod"
POSTGRES_USER="postgres"
POSTGRES_PASSWORD="password"
POSTGRES_SERVER="localhost"
POSTGRES_PORT=5432
POSTGRES_DB="todo_app"
```

### Installation
1.  **Install Dependencies**:
    ```bash
    pip install "fastapi[all]" sqlalchemy asyncpg alembic python-jose[cryptography] passlib[bcrypt]
    ```

2.  **Start Database (Docker)**:
    Make sure Docker Desktop is running.
    ```bash
    docker-compose up -d
    ```

3.  **Initialize Database Schema**:
    ```bash
    # Run Migrations
    alembic upgrade head
    ```

4.  **Run Server**:
    ```bash
    uvicorn app.main:app --reload
    ```

## API Documentation
Once the server is running, visit:
- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Features
- **User Authentication**: Secure Login/Register flows.
- **Todo Management**: Create, Read, Update, Delete todos.
- **Data Privacy**: Users can only access their own todos.