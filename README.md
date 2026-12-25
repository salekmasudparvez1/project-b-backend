# Project Two

Project Two is a full-stack application with a Next.js frontend and a FastAPI
backend. The backend currently provides user authentication and account
management backed by PostgreSQL; the frontend is being developed separately.

## Repository structure

- `backend/` — FastAPI API, authentication endpoints, SQLAlchemy models, and
  Alembic migrations. See [backend/README.md](backend/README.md) for setup,
  configuration, and API details.
- `frontend/` — Next.js application using React and Redux Toolkit.

## Run the frontend

```bash
cd frontend
pnpm install
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000).

## Run the backend

The backend requires Python 3.13 and PostgreSQL. Configure its environment
variables in `backend/.env`, then run:

```bash
cd backend
uv sync
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

The API is available at [http://localhost:8000](http://localhost:8000), with
interactive documentation at [http://localhost:8000/docs](http://localhost:8000/docs).
