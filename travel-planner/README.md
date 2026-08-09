# Travel Planner

This is my first Agentic AI, MCP, and RAG-based project. It is a FastAPI-based travel-planner scaffold with async database access, Alembic migrations, logging, and placeholder modules for agents, RAG, LLM, repositories, services, and background workers.

## Project Layout

The codebase is organized around a simple production-style pattern:

```text
travel-planner/
├── alembic.ini                # Alembic configuration
├── cli.py                     # CLI entry point
├── pyproject.toml             # Project metadata and dependencies
├── README.md                  # Project guide
├── alembic/                   # Database migration environment
├── app/                       # Application package
│   ├── main.py                # FastAPI app entry point
│   ├── api/                   # HTTP routers and versioned endpoints
│   ├── core/                  # Settings, logging, lifecycle, errors
│   ├── db/                    # SQLAlchemy base, engine, session, models
│   ├── llm/                   # LLM helpers and prompt utilities
│   ├── rag/                   # Retrieval and embedding utilities
│   ├── repositories/          # Data access layer
│   ├── schemas/               # Pydantic schemas
│   ├── services/              # Business logic layer
│   ├── utils/                 # Shared helpers
│   └── workers/               # Celery and background job support
├── data/                      # Raw and processed data files
├── docker/                    # Docker assets
├── docs/                      # Project documentation
├── notebooks/                 # Exploration notebooks
├── scripts/                   # Utility scripts
└── tests/                     # Automated tests
```

The current app package is intentionally scaffolded for growth. The pieces already wired into the running API are `app/main.py`, `app/api/router.py`, `app/api/v1/health.py`, `app/core/config.py`, `app/core/lifespan.py`, `app/db/engine.py`, and `app/db/session.py`.

## Create The UV Environment

From the project root:

```bash
cd /app/travel-planner
uv venv .venv
source .venv/bin/activate
uv sync --group dev
```

You can also skip manual activation and run commands directly with `uv run ...`.

## Environment Setup

Copy `app/.env.example` to `app/.env` and fill in the values for your environment.

Important settings come from `app/core/config.py`:

- `APP_NAME`
- `APP_VERSION`
- `APP_ENV`
- `HOST`
- `PORT`
- `LOG_LEVEL`
- `POSTGRES_SERVER`
- `POSTGRES_PORT`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_DATABASE`
- `POSTGRES_APP_USERNAME`
- `POSTGRES_APP_PASSWORD`
- `POSTGRES_APP_DATABASE`

The app builds its SQLAlchemy URL from those values and uses the async `asyncpg` driver at runtime.

## Alembic Setup

The database migration stack is already configured through `alembic.ini` and `alembic/env.py`.

`alembic/env.py` imports `Base.metadata` from `app.db.base`, so new SQLAlchemy models placed under `app/db/models/` can be picked up by autogenerate.

### Create A New Migration

```bash
uv run alembic revision --autogenerate -m "describe change"
```

### Apply Migrations

```bash
uv run alembic upgrade head
```

### Useful Alembic Commands

```bash
uv run alembic current
uv run alembic history
uv run alembic downgrade -1
```

## Run Tests

```bash
uv run pytest
```

There are no committed test files in the current scaffold yet, so `pytest` will report no collected tests until you add them under `tests/`.

## Start The App

```bash
uv run uvicorn app.main:app --reload
```

The app listens on the host and port from `.env` or the defaults in `app/core/config.py`.

## APIs

The currently implemented API surface is small and intentional:

1. `GET /`
   - Root smoke test.
   - Returns a simple message confirming the service is running.

2. `GET /api/health`
   - Health check endpoint.
   - Returns service status, environment, and version.

The router is mounted in `app/main.py` under the `/api` prefix, and `app/api/router.py` includes the versioned health router.

## API Flow

For the current codebase, the normal request flow is:

1. Start the app with Uvicorn.
2. Call `GET /` for a quick smoke check.
3. Call `GET /api/health` to verify the service, environment, and version.
4. Add new feature routers under `app/api/v1/` and include them from `app/api/router.py` when you expand the API.

## Important Aspects

- `app/main.py` sets up FastAPI, request logging middleware, and a global exception handler.
- `app/core/lifespan.py` verifies the database connection on startup and disposes the engine on shutdown.
- `app/db/engine.py` and `app/db/session.py` provide the async SQLAlchemy engine and session dependency.
- `app/core/config.py` loads settings from `app/.env` with sensible defaults.
- `app/db/models/__init__.py` is currently empty, so this is where future ORM models should be imported for Alembic autogenerate.
- `app/llm/`, `app/rag/`, `app/agents/`, `app/services/`, `app/repositories/`, and `app/workers/` are scaffolded for the agentic AI and RAG workflow that this project is meant to grow into.
- `data/raw/` and `data/processed/` are available for local datasets and pipeline outputs.
- `docker/` and the top-level compose files support containerized development.

## Notes

- This project is a starter scaffold, so some modules are intentionally lightweight until the feature set grows.
- Live trading and production automation should only be added after careful validation, testing, and risk controls.
