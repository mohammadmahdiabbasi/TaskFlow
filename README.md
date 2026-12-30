# TaskFlow API

A Task Management REST API built with **FastAPI**, **SQLAlchemy**, and **JWT Authentication**.

TaskFlow allows users to create and manage their personal tasks through a secure RESTful API. It includes user authentication, task ownership, database migrations, pagination, searching, and sorting.

## Features

- User registration and login
- Secure password hashing using `pwdlib`
- JWT-based authentication
- Access token expiration
- User profile retrieval, update, and deletion
- Create, read, update, and delete tasks (CRUD)
- User-specific task management
- Task ownership validation
- Task status management
- Pagination with `skip` and `limit`
- Search tasks by title
- Sort tasks by ID, title, or status
- SQLAlchemy ORM integration
- SQLite database
- Database migrations using Alembic
- Database constraints and cascade deletion
- Automated tests using Pytest

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| FastAPI | Web Framework |
| SQLAlchemy | ORM |
| SQLite | Database |
| Alembic | Database Migrations |
| Pydantic | Data Validation |
| PyJWT | JWT Authentication |
| pwdlib | Password Hashing |
| Pytest | Testing |

## Project Structure

```text
TaskFlow/
│
├── alembic/
│   └── versions/
│
├── app/
│   ├── routers/
│   │   ├── users.py
│   │   └── tasks.py
│   │
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── db_dependencies.py
│   ├── dependencies.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   └── token.py
│
├── tests/
│   ├── conftest.py
│   └── test_main.py
│
├── .gitignore
├── alembic.ini
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/mohammadmahdiabbasi/TaskFlow.git
cd TaskFlow
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

Install the packages used by the project:

```bash
pip install fastapi uvicorn sqlalchemy alembic "pydantic[email]" PyJWT pwdlib pytest httpx
```

### 5. Configure environment variables

Set a secure secret key before running the application.

**macOS / Linux:**

```bash
export SECRET_KEY="your-secure-secret-key"
```

**Windows PowerShell:**

```powershell
$env:SECRET_KEY="your-secure-secret-key"
```

Do not commit your real secret key to GitHub.

### 6. Apply database migrations

```bash
alembic upgrade head
```

### 7. Run the application

```bash
python3 -m uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## API Endpoints

### Authentication & Users

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users/register` | Register a new user |
| POST | `/users/login` | Login and receive JWT token |
| GET | `/users/me` | Get current user profile |
| PATCH | `/users/me` | Update current user profile |
| DELETE | `/users/me` | Delete current user account |

### Tasks

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks/` | Create a new task |
| GET | `/tasks/` | Get current user's tasks |
| GET | `/tasks/user/{user_id}` | Get tasks belonging to a user |
| GET | `/tasks/{task_id}` | Get a specific task |
| PATCH | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

### Task Query Parameters

The task listing endpoint supports:

| Parameter | Description | Default |
|---|---|---|
| `skip` | Number of records to skip | `0` |
| `limit` | Maximum number of records (1–100) | `10` |
| `search` | Search tasks by title | None |
| `sort_by` | Sort by `id`, `title`, or `status` | `id` |
| `order` | Sorting direction: `asc` or `desc` | `asc` |

## Authentication

TaskFlow uses JSON Web Tokens (JWT) to protect authenticated endpoints.

After logging in, the API returns an access token.

Include the token in the Authorization header when accessing protected endpoints:

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

Access tokens expire after 30 minutes.

Passwords are hashed before being stored in the database.

## Task Statuses

Each task supports one of the following statuses:

- `Pending`
- `In_Progress`
- `Completed`

## Database Migrations

Alembic is used to manage database schema changes.

Apply migrations:

```bash
alembic upgrade head
```

Check the current migration:

```bash
alembic current
```

View available migration heads:

```bash
alembic heads
```

## Running Tests

Run the automated test suite:

```bash
python3 -m pytest -v
```

Current test status:

**17 tests passed.**

## Future Improvements

- Docker support
- API rate limiting
- Improved test coverage
- PostgreSQL support

## Author

**Mohammad Mahdi Abbasi**

GitHub: [@mohammadmahdiabbasi](https://github.com/mohammadmahdiabbasi)

---

If you find this project useful, consider giving it a star!