# Calculator API — Prompts & Reference

## What Was Built

A **FastAPI calculator API** with arithmetic endpoints, a safe expression parser, in-memory history tracking, a **single-page HTML calculator UI**, and a **Dockerized deployment** optimized for small image size.

---

## Project Structure

```
app/
  main.py            — FastAPI app with all routes (health, arithmetic, calculate, history, UI)
  static/
    index.html       — Single-page calculator UI (HTML + CSS + JS, served at GET /)
tests/
  conftest.py        — Pytest fixtures (async httpx client, history reset)
  test_main.py       — 26 tests covering all endpoints and edge cases
requirements.txt     — Runtime + dev dependencies
Dockerfile           — Optimized slim image (~140–180 MB)
.dockerignore        — Excludes dev files (tests/, __pycache__/, .git/, etc.)
prompts.md           — This file
```

---

## What Each Part Does

### API Endpoints

| Endpoint | Method | What it does |
|---|---|---|
| `GET /` | GET | Serves the calculator UI (single HTML page with buttons, display, history panel) |
| `GET /health` | GET | Returns `{"status": "ok"}` — use for health checks |
| `POST /add` | POST | Adds two numbers: `{"a": 2, "b": 3}` → `{"result": 5.0}` |
| `POST /subtract` | POST | Subtracts: `{"a": 10, "b": 4}` → `{"result": 6.0}` |
| `POST /multiply` | POST | Multiplies: `{"a": 3, "b": 7}` → `{"result": 21.0}` |
| `POST /divide` | POST | Divides: `{"a": 10, "b": 2}` → `{"result": 5.0}` (returns 400 on division by zero) |
| `POST /power` | POST | Exponentiation: `{"a": 2, "b": 8}` → `{"result": 256.0}` |
| `POST /calculate` | POST | Safe expression parser (no eval): `{"expression": "2 + 3 * 4"}` → `{"result": 14.0}` |
| `GET /history` | GET | Returns last 20 calculations (endpoint, input, result) |
| `GET /docs` | GET | Auto-generated Swagger UI (FastAPI built-in) |

### Calculator UI (`GET /`)

- **Display area** — shows the current expression, the result, and friendly error messages on 400 errors
- **Buttons** — digits 0–9, decimal point, operators (+, −, ×, /, ^ for power), parentheses, AC (clear all), = (calculate)
- **History panel** — auto-loads from `GET /history` on page load, refreshes every 3 seconds
- **Error handling** — displays the API's `detail` message (e.g. "Division by zero is not allowed") in red

### Docker Optimization

The Dockerfile was optimized to keep the image **under 200 MB**:

1. **`python:3.12-slim` base** — already small (~140 MB) vs. full image (~1 GB)
2. **Only runtime packages installed** — `fastapi`, `uvicorn`, `pydantic` (not `pytest`, `httpx`, `pytest-asyncio`)
3. **`--no-cache-dir`** — pip does not store cached wheels in the image
4. **`rm -rf /root/.cache`** — cleans up any leftover pip cache
5. **Layer caching** — requirements installed *before* `COPY app/`, so code changes don't reinstall packages
6. **Non-root user** — runs as `appuser` for security
7. **`.dockerignore`** — excludes `tests/`, `__pycache__/`, `.git/`, `.euron/`, etc.

---

## How to Run

### Locally (no Docker)
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
# Open http://localhost:8000 in a browser
```

### In Docker
```bash
# Build
docker build -t calculator-api .

# Run
docker run -p 8000:8000 calculator-api
# Open http://localhost:8000 in a browser
```

### Run Tests
```bash
python -m pytest -q
```

---

## API Call Examples

### Health Check
```bash
curl http://localhost:8000/health
# {"status": "ok"}
```

### Arithmetic Operations
```bash
curl -X POST http://localhost:8000/add -H "Content-Type: application/json" -d '{"a": 2, "b": 3}'
# {"result": 5.0}

curl -X POST http://localhost:8000/subtract -H "Content-Type: application/json" -d '{"a": 10, "b": 4}'
# {"result": 6.0}

curl -X POST http://localhost:8000/multiply -H "Content-Type: application/json" -d '{"a": 3, "b": 7}'
# {"result": 21.0}

curl -X POST http://localhost:8000/divide -H "Content-Type: application/json" -d '{"a": 10, "b": 2}'
# {"result": 5.0}

curl -X POST http://localhost:8000/power -H "Content-Type: application/json" -d '{"a": 2, "b": 8}'
# {"result": 256.0}
```

### Expression Calculator (safe, no eval)
```bash
curl -X POST http://localhost:8000/calculate -H "Content-Type: application/json" -d '{"expression": "(2 + 3) * 4"}'
# {"result": 20.0}

curl -X POST http://localhost:8000/calculate -H "Content-Type: application/json" -d '{"expression": "2 + 3 * 4"}'
# {"result": 14.0}  (respects operator precedence)
```

### History
```bash
curl http://localhost:8000/history
# [{"endpoint": "/add", "input_data": {"a": 2, "b": 3}, "result": 5.0}, ...]
```

### Error Handling (400 response)
```bash
curl -X POST http://localhost:8000/divide -H "Content-Type: application/json" -d '{"a": 1, "b": 0}'
# {"detail": "Division by zero is not allowed"}

curl -X POST http://localhost:8000/calculate -H "Content-Type: application/json" -d '{"expression": "2 +"}'
# {"detail": "Unexpected end of expression"}
```

### Interactive Swagger Docs
```bash
curl http://localhost:8000/docs
# Open http://localhost:8000/docs in a browser for interactive API testing
```

---

## Tests (26 total, all passing)

- **Health** — 1 test
- **Arithmetic endpoints** — 7 tests (add, subtract, multiply, divide, divide-by-zero, power, negative numbers, floats)
- **Input validation** — 2 tests (non-number rejected, missing field rejected)
- **Expression calculator** — 9 tests (simple add, precedence, parentheses, power, division by zero, invalid expression, empty expression, missing field, nested parentheses, mixed operations, invalid character)
- **History** — 4 tests (initially empty, records calculations, keeps last 20, includes calculate endpoint)

Run: `python -m pytest -q`
