# Secure TODO API

A production-ready RESTful API for managing TODO items, demonstrating secure authentication, role-based access control, and clean architecture.

## 1. Project Overview
This backend application allows users to register, login, and manage their private TODO lists. It strictly enforces data privacy (users see only their own items) and includes administrative features for user management.

## 2. Tech Stack & Reasoning
- **Python 3.12+**: Modern, typed Python for robust development.
- **FastAPI**: Chosen for its high performance, automatic validation (Pydantic), and built-in OpenAPI documentation.
- **PostgreSQL (Async)**: A robust relational database. We use the `asyncpg` driver for high-concurrency performance.
- **SQLAlchemy (Async)**: The industry-standard ORM, allowing safe database interactions and preventing SQL injection.
- **Alembic**: For reliable database schema migrations.
- **Argon2**: Chosen over bcrypt for superior resistance to GPU-based cracking attacks.
- **PyJWT**: For stateless, scalable token-based authentication.

## 3. Setup Instructions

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
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
```

### Database Configuration
We use **Docker** to spin up a PostgreSQL instance easily.
```bash
docker-compose up -d
```
This starts the database on port `5432`.

### How to Run Locally
1.  **Clone & Enter Directory**:
    ```bash
    git clone <repo-link>
    cd AlphaBits-Task-1
    ```
2.  **Create Virtual Environment**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```
3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run Migrations**:
    Apply the database schema:
    ```bash
    alembic upgrade head
    ```
5.  **Start Server**:
    ```bash
    uvicorn app.main:app --reload
    ```

## 4. Authentication Flow
1.  **Registration**: User signs up. Password is hashed using **Argon2** (salt is handled automatically by the library).
2.  **Login**: User sends credentials. Server verifies hash and issues an **Access Key** (JWT, 30 min) and **Refresh Token** (JWT, 7 days).
3.  **Authorization**: Protected endpoints require the `Authorization: Bearer <token>` header.
4.  **Token Refresh**: When the access token expires, the client sends the Refresh Token to `/api/v1/auth/refresh` to get a new Access Token.
5.  **Role-Based Access**: Some endpoints (like `/users`) check if `user.role == "admin"`.

## 5. API Endpoint List

### Authentication
- `POST /api/v1/auth/register`: Register a new user (Optional `role` field).
- `POST /api/v1/auth/login`: Login to receive Access and Refresh tokens.
- `POST /api/v1/auth/refresh`: Get a new Access token using a Refresh token.
- `GET /api/v1/auth/me`: Get current user profile.
- `POST /api/v1/auth/logout`: Logout (Client logic).
- `GET /api/v1/auth/users`: **[Admin]** List all users.

### Todos Management
- `POST /api/v1/todos/`: Create a new TODO.
- `GET /api/v1/todos/`: List all TODOs (Filter: `?status=pending`, Pagination: `?skip=0&limit=100`).
- `GET /api/v1/todos/{id}`: Get a single TODO.
- `PUT /api/v1/todos/{id}`: Update a TODO.
- `DELETE /api/v1/todos/{id}`: Delete a TODO.

## 6. Assumptions & Design Decisions
- **Statelessness**: The backend is stateless to allow horizontal scaling. Session state is contained entirely within the JWTs.
- **Security First**: 
    - Moved from `bcrypt` to `argon2` for better security.
    - Implemented strict Input Validation using Pydantic schemas.
    - All Todo access is scoped to `owner_id` to prevent **IDOR** attacks.
- **Layered Architecture**: Code is organized into `api` (routes), `core` (config), `models` (db), and `schemas` (pydantic) for maintainability.