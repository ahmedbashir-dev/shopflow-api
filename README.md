# ShopFlow API

ShopFlow API is an e-commerce REST API built with Python and FastAPI. 
The project aims to demonstrate backend development, 
API testing, test automation, and performance testing using real-world 
e-commerce scenarios.

## Project Objectives

- Build a RESTful API using FastAPI.
- Follow clean architecture and industry-standard development practices.
- Implement authentication and role-based authorization.
- Support product, inventory, cart, and order management.
- Enable API testing and automation using Postman.
- Support automated testing.

## Technology Stack

### Core Technologies

- Python 3.12
- FastAPI
- Uvicorn
- uv — Python package and dependency management

### Development Tools

- Pytest — Automated testing
- HTTPX — HTTP client and API testing
- Ruff — Code linting and formatting
- Git — Version control

## Getting Started

### Prerequisites

Ensure that the following tools are installed:

- Git
- uv

### Clone the Repository

```bash
git clone <repository-url>
cd shopflow-api
```

### Set Up the Python Environment

Install the required Python version:

```bash
uv python install 3.12
```

Install project dependencies:

```bash
uv sync --locked
```

Verify the Python version:

```bash
uv run python --version
```

## Application Configuration

Copy `.env.example` to `.env` for local development.

```bash
cp .env.example .env
```

| Variable | Default |
|---|---|
| SHOPFLOW_APP_NAME | ShopFlow API |
| SHOPFLOW_ENVIRONMENT | development |
| SHOPFLOW_DEBUG | false |
| SHOPFLOW_DOCS_ENABLED | true |

Runtime environment variables override dotenv values. Never commit `.env`.
Restart the application after changing configuration.

## Running the Application

```bash
uv run --locked uvicorn app.main:app --reload
```

- Base URL: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI: http://127.0.0.1:8000/openapi.json

## Local PostgreSQL

Prerequisites: Docker Engine or Docker Desktop and Docker Compose v2.

Copy `.env.postgres.example` to `.env.postgres` if it does not exist.
Set a strong local password in `POSTGRES_PASSWORD`.

```bash
docker compose --env-file .env.postgres up -d --wait
docker compose --env-file .env.postgres ps
```

Default local connection: `127.0.0.1:5432`, database `shopflow`, user `shopflow`.

Stop the infrastructure without deleting its persistent data:

```bash
docker compose --env-file .env.postgres down
```

Never commit the local credential file.
The FastAPI application is not connected to PostgreSQL yet.

## Database Integration

Set `SHOPFLOW_DATABASE_URL` in the ignored local `.env` using
`postgresql+psycopg` and the published PostgreSQL host port.

Start PostgreSQL with Docker Compose before running database operations.
The default unit test suite does not require PostgreSQL.

```bash
uv run --locked python -m pytest -q
```

To run real database integration tests, create local `shopflow_test` and
configure the ignored `.env.test` with its connection URL:

```bash
uv run --locked python -m pytest -m integration -v
```

Never commit actual database credentials.

### Health Check

| Method | Endpoint | Description |
|---|---|---|
| GET | /health/live | Verify application liveness |

```json
{"status": "ok"}
```

## Running Automated Tests

```bash
uv run --locked python -m pytest -v
```


## Code Quality

Run the linter:

```bash
uv run ruff check .
```

Check code formatting:

```bash
uv run ruff format --check .
```

Format the source code:

```bash
uv run ruff format .
```

## Project Status

The project is currently under active development.

- [x] Project planning and requirements
- [x] Database and API design
- [x] Python environment setup
- [x] Dependency management
- [ ] FastAPI application initialization
- [ ] Database integration
- [ ] Authentication and authorization
- [ ] Product and inventory management
- [ ] Cart and order management
- [ ] API test automation
- [ ] Performance testing
- [ ] Deployment

## Author

[Ahmed Bashir](https://linkedin.com/in/ahmedbashir-dev)