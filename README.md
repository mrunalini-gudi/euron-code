<<<<<<< HEAD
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
=======
# 🧮 Calculator API

A lightweight REST API and web calculator built with **FastAPI** and **Python 3.14**.

- Basic arithmetic: `POST /add`, `/subtract`, `/multiply`, `/divide`, `/power`
- Safe expression parser: `POST /calculate` (no `eval` / `exec`)
- Calculation history: `GET /history` (keeps last 20 results)
- Interactive UI at `http://localhost:8000/`
- Full API docs at `http://localhost:8000/docs`

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/calculator-api.git
cd calculator-api
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. (Optional) Create a `.env` file
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3

```bash
cp .env.example .env
```

<<<<<<< HEAD
Then add your variables to `.env`. The `.env` file is in `.gitignore` and will never be committed.
=======
The app works out of the box without any secret keys. Use `.env` only if you add configuration later.

---

## Running locally

```bash
uvicorn app.main:app --reload --port 8000
```

Then open **[http://localhost:8000](http://localhost:8000)** in your browser.

- **Calculator UI** → `http://localhost:8000/`
- **API docs** → `http://localhost:8000/docs`
- **Health check** → `http://localhost:8000/health`

---

## Docker

### Build the image

```bash
docker build --no-cache -t calculator-api .
```

### Run the container

```bash
docker run -it --rm -p 8000:8000 --name calc calculator-api
```

The app will be available at **[http://localhost:8000](http://localhost:8000)**.

---

## Tests

```bash
python -m pytest tests/ -q
```

---

## API Endpoints

| Method | Path         | Body                              | Description       |
|--------|-------------|-----------------------------------|-------------------|
| GET    | `/health`   | —                                 | Health check      |
| POST   | `/add`      | `{"a": 3, "b": 4}`                | Addition          |
| POST   | `/subtract` | `{"a": 10, "b": 3}`               | Subtraction       |
| POST   | `/multiply` | `{"a": 3, "b": 4}`                | Multiplication    |
| POST   | `/divide`   | `{"a": 10, "b": 2}`               | Division          |
| POST   | `/power`    | `{"a": 2, "b": 8}`                | Exponentiation    |
| POST   | `/calculate`| `{"expression": "2 + 3 * 4"}`    | Safe expression   |
| GET    | `/history`  | —                                 | Last 20 results   |

---

## Screenshots

### API Docs (`/docs`)

![API Docs](screenshots/docs.png)

### Calculator App (`/`)

![Calculator](screenshots/calculator.png)

---
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3

## Project Structure

```
<<<<<<< HEAD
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
=======
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app & routes
│   ├── models.py        # Pydantic request/response models
│   └── parser.py        # Safe recursive-descent expression parser
├── static/
│   └── index.html       # Calculator UI
├── tests/
│   └── test_main.py     # Pytest test suite
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## Security

- **No `eval` / `exec`**: expression parsing uses a hand-written recursive-descent parser.
- **XSS-protected UI**: history entries are rendered via `textContent` (not `innerHTML`).
- **Parameterised**: all API input is validated through Pydantic models.
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3
