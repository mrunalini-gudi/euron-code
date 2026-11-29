# Calculator API

A FastAPI-based calculator with arithmetic endpoints, a safe expression parser, in-memory history tracking, a single-page calculator UI, and Docker support.

[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)](https://fastapi.tiangolo.com/)
[![Tests](https://img.shields.io/badge/Tests-26_passing-brightgreen)](tests/test_main.py)

## Screenshots

### Calculator UI (`GET /`)

![Calculator UI](screenshots/calculator-ui.png)

### Swagger Docs (`GET /docs`)

![Swagger Docs](screenshots/swagger-docs.png)

## Features

- **Arithmetic endpoints**: `POST /add`, `/subtract`, `/multiply`, `/divide`, `/power`
- **Expression calculator**: `POST /calculate` — safe parser, no `eval`
- **History**: `GET /history` — last 20 calculations, auto-refreshed in the UI
- **Health check**: `GET /health`
- **Interactive docs**: `GET /docs` (Swagger UI)
- **Calculator UI**: Single HTML page with buttons, display, history panel, friendly errors
- **Dockerized**: Slim image (~140–180 MB), non-root user, optimized layer caching

## Setup

### Prerequisites

- Python 3.12+
- Docker (optional, for containerized deployment)

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Locally

```bash
uvicorn app.main:app --reload --port 8000
```

Then open [http://localhost:8000](http://localhost:8000) in a browser.

### Run Tests

```bash
python -m pytest -q
```

## Docker

### Build

```bash
docker build -t calculator-api .
```

### Run

```bash
docker run -p 8000:8000 calculator-api
```

Then open [http://localhost:8000](http://localhost:8000) in a browser.

### Image Size

The image is kept under 200 MB by:

- Using `python:3.12-slim` as the base (~140 MB)
- Installing only runtime packages (`fastapi`, `uvicorn`, `pydantic`)
- Using `--no-cache-dir` for pip and cleaning `/root/.cache`
- Excluding dev files (`tests/`, `__pycache__/`, `.git/`) via `.dockerignore`
- Preserving Docker layer caching (requirements installed before source code)

## API Endpoints

| Method | Endpoint | Description | Example Request |
|---|---|---|---|
| `GET` | `/` | Calculator UI | - |
| `GET` | `/health` | Health check | Returns `{"status": "ok"}` |
| `POST` | `/add` | Add two numbers | `{"a": 2, "b": 3}` → `{"result": 5.0}` |
| `POST` | `/subtract` | Subtract | `{"a": 10, "b": 4}` → `{"result": 6.0}` |
| `POST` | `/multiply` | Multiply | `{"a": 3, "b": 7}` → `{"result": 21.0}` |
| `POST` | `/divide` | Divide | `{"a": 10, "b": 2}` → `{"result": 5.0}` |
| `POST` | `/power` | Exponentiation | `{"a": 2, "b": 8}` → `{"result": 256.0}` |
| `POST` | `/calculate` | Expression parser | `{"expression": "(2 + 3) * 4"}` → `{"result": 20.0}` |
| `GET` | `/history` | Last 20 calculations | Returns array of entries |
| `GET` | `/docs` | Swagger UI | Interactive documentation |

## Environment Variables

No environment variables are required for this project. If you add API keys or secrets later, create a `.env` file from the template:

```bash
cp .env.example .env
```

Then add your variables to `.env`. The `.env` file is in `.gitignore` and will never be committed.

## Project Structure

```
app/
  main.py            — FastAPI application (routes, expression parser, models)
  static/
    index.html       — Calculator UI (HTML + CSS + JS)
tests/
  conftest.py        — Pytest fixtures (async client, history reset)
  test_main.py       — 26 tests
requirements.txt     — Runtime and dev dependencies
Dockerfile           — Optimized slim image
.dockerignore        — Excludes dev files from Docker build
.gitignore           — Excludes .env, __pycache__, etc.
.env.example         — Template for environment variables
prompts.md           — Detailed usage prompts and reference
```
