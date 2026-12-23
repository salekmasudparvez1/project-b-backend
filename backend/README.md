# Project Two - FastAPI Backend

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?logo=sqlalchemy&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?logo=pydantic&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![uv](https://img.shields.io/badge/uv-DE5FE9?logo=uv&logoColor=white)

FastAPI backend for the Project Two application. It provides user registration,
login, JWT-based authentication, refresh-cookie sessions, profile updates, and
platform-admin user management backed by PostgreSQL.

## Features

- FastAPI application with automatic Swagger UI and ReDoc documentation
- Pydantic v2 request validation
- PostgreSQL with SQLAlchemy 2 ORM models
- Alembic database migrations
- Bcrypt password hashing through Passlib
- JWT access and refresh tokens
- HTTP-only refresh-cookie sessions
- CORS configuration through environment variables
- Platform-admin role checks for administrative operations
- Docker and Podman support

## Tech Stack

| Area | Technology |
| --- | --- |
| Language | Python 3.13 |
| API framework | FastAPI / Uvicorn |
| Database | PostgreSQL |
| ORM | SQLAlchemy 2 |
| Validation | Pydantic 2 / Pydantic Settings |
| Authentication | python-jose, Passlib / bcrypt |
| Migrations | Alembic |
| Package management | uv |
| Containers | Docker / Podman |

## Project Structure

```text
backend/
├── app/
│   ├── core/
│   │   └── config.py          # Environment settings
│   ├── db/
│   │   ├── base.py            # SQLAlchemy declarative base
│   │   ├── deps.py            # Database and authentication dependencies
│   │   └── session.py         # Engine and database session
│   ├── modules/auth/
│   │   ├── models.py          # Users, sessions, and verification models
│   │   ├── routes.py          # Authentication and user routes
│   │   ├── services.py        # Registration and login services
│   │   ├── shcema.py          # Pydantic schemas
│   │   └── utils.py           # Password and JWT helpers
│   └── main.py                # Application entry point
├── migration/
│   └── versions/              # Alembic migration files
├── Dockerfile
├── pyproject.toml
├── uv.lock
└── requirements.txt
```

## API Routes

All authentication routes are served under `/auth`.

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Application status page |
| `GET` | `/docs` | Swagger UI |
| `GET` | `/redoc` | ReDoc |
| `GET` | `/auth/` | List users; platform-admin only |
| `POST` | `/auth/register` | Register a user |
| `POST` | `/auth/login` | Authenticate and receive an access token |
| `POST` | `/auth/refresh` | Issue a new access token |
| `POST` | `/auth/logout` | Revoke the refresh session |
| `GET` | `/auth/me` | Return the authenticated user |
| `PATCH` | `/auth/update-profile/{user_id}` | Update profile fields |
| `PATCH` | `/auth/update/{user_id}` | Update a user; platform-admin only |
| `DELETE` | `/auth/delete/{user_id}` | Soft-delete a user; platform-admin only |

Protected routes expect an access token in the `Authorization` header:

```text
Authorization: Bearer <access_token>
```

Login and refresh operations use the refresh-token cookie configured by
`REFRESH_COOKIE_NAME`.

## Environment Variables

Create a `.env` file in the backend directory:

```env
ENVIRONMENT=development
DEBUG=false
APP_NAME=e-commerce-server
POSTGRESQL_URL=postgresql+psycopg://postgres:password@localhost:5432/project_two
CORS_ORIGINS=["http://localhost:3000"]

JWT_ACCESS_TOKEN_SECRET=replace-with-a-long-random-access-secret
JWT_REFRESH_TOKEN_SECRET=replace-with-a-long-random-refresh-secret
JWT_ACCESS_TOKEN_ALGO=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_MINUTES=10080
REFRESH_COOKIE_NAME=refresh_token
ACCESS_COOKIE_NAME=access_token
```

Use separate, strong secrets for access and refresh tokens in deployed
environments. Use HTTPS and a restrictive CORS origin list in production.

## Local Setup

Python 3.13 and a PostgreSQL database are required.

### With uv

```bash
cd backend
uv sync
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`. Interactive documentation
is available at:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### With pip

```bash
cd backend
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

## Database Setup

The application imports SQLAlchemy models and calls `create_all` during startup.
Alembic migrations are also included in `migration/versions`.

Create or update the database schema with:

```bash
uv run alembic upgrade head
```

To generate a new migration after changing a model:

```bash
uv run alembic revision --autogenerate -m "describe the change"
```

## Run with Docker or Podman

```bash
cd backend
podman build -t project-two-backend .
podman run --env-file .env -p 8000:8000 project-two-backend
```

Docker is also supported by replacing `podman` with `docker` in the commands
above. The container uses `PORT` when set and defaults to port `8000`.

## Testing

No dedicated test directory is included at present. If tests are added, run
them with:

```bash
uv run pytest
```

Before deployment, also verify registration, login, refresh, logout,
profile updates, admin authorization, and PostgreSQL migrations.

## Author

**Salek Masud Parvez** - AI/ML Engineer and Full-Stack/Backend Developer

- Portfolio: https://parvez.dev
- Email: salekmasudparvez@gmail.com
