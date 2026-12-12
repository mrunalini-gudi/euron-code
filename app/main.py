from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from pydantic import BaseModel

from app.models import Expression, HistoryEntry, Operand, Result
from app.parser import ParseError, parse_and_eval

app = FastAPI(title="Calculator API")

# Serve the calculator UI
STATIC_DIR = Path(__file__).resolve().parent.parent / "static"
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/")
def index():
    from fastapi.responses import HTMLResponse
    return HTMLResponse(Path(STATIC_DIR / "index.html").read_text())

# In-memory history: most-recent first
_history: list[dict[str, object]] = []

HISTORY_LIMIT = 20


def _fmt(n: float) -> str:
    """Format a number without trailing .0 when it is an integer."""
    return str(int(n)) if n == int(n) else str(n)


def _push_history(expression: str, result: float) -> None:
    _history.insert(0, {"expression": expression, "result": result})
    if len(_history) > HISTORY_LIMIT:
        _history.pop()


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/add")
def add(body: Operand) -> Result:
    result = body.a + body.b
    _push_history(f"{_fmt(body.a)} + {_fmt(body.b)}", result)
    return Result(result=result)


@app.post("/subtract")
def subtract(body: Operand) -> Result:
    result = body.a - body.b
    _push_history(f"{_fmt(body.a)} - {_fmt(body.b)}", result)
    return Result(result=result)


@app.post("/multiply")
def multiply(body: Operand) -> Result:
    result = body.a * body.b
    _push_history(f"{_fmt(body.a)} * {_fmt(body.b)}", result)
    return Result(result=result)


@app.post("/divide")
def divide(body: Operand) -> Result:
    if body.b == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    result = body.a / body.b
    _push_history(f"{_fmt(body.a)} / {_fmt(body.b)}", result)
    return Result(result=result)


@app.post("/power")
def power(body: Operand) -> Result:
    result = body.a ** body.b
    _push_history(f"{_fmt(body.a)} ** {_fmt(body.b)}", result)
    return Result(result=result)


@app.post("/calculate")
def calculate(body: Expression) -> Result:
    try:
        result = parse_and_eval(body.expression)
    except ParseError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    _push_history(body.expression, result)
    return Result(result=result)


@app.get("/history")
def history() -> list[HistoryEntry]:
    return [HistoryEntry(**entry) for entry in _history]