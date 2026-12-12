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

```bash
cp .env.example .env
```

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

![API Docs](screenshots/swagger-docs.png)

### Calculator App (`/`)

![Calculator](screenshots/calculator-ui.png)

---

## Project Structure

```
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app & routes
│   ├── models.py        # Pydantic request/response models
│   └── parser.py        # Safe recursive-descent expression parser
├── static/
│   └── index.html       # Calculator UI
├── tests/
│   ├── conftest.py      # Pytest fixtures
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
