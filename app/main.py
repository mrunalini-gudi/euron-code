<<<<<<< HEAD
"""Calculator API — arithmetic endpoints with history tracking."""

from __future__ import annotations

import operator
from collections import deque
from typing import Any, Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from pydantic import BaseModel, Field

app = FastAPI(title="Calculator API")

_STATIC_DIR = Path(__file__).resolve().parent / "static"

# --- in-memory history (last 20 calculations) ---
_history: deque[dict[str, Any]] = deque(maxlen=20)


# ---------------------------------------------------------------------------
# Pydantic models
# ---------------------------------------------------------------------------

class NumberPair(BaseModel):
    a: float = Field(..., description="First number")
    b: float = Field(..., description="Second number")


class Expression(BaseModel):
    expression: str = Field(..., description="Infix expression, e.g. '2 + 3 * 4'")


class Result(BaseModel):
    result: float


class HistoryEntry(BaseModel):
    endpoint: str
    input_data: Any
    result: float


# ---------------------------------------------------------------------------
# Safe expression parser  (no eval)
# ---------------------------------------------------------------------------

_TOKEN_MAP: dict[str, callable[[float, float], float]] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "**": operator.pow,
}


def _tokenize(expr: str) -> list[str]:
    """Split an infix expression into numbers and operator tokens."""
    tokens: list[str] = []
    buf = ""
    i = 0
    while i < len(expr):
        ch = expr[i]
        if ch.isspace():
            if buf:
                tokens.append(buf)
                buf = ""
        elif ch in "+-*/" or (ch == "*" and i + 1 < len(expr) and expr[i + 1] == "*"):
            if buf:
                tokens.append(buf)
                buf = ""
            if ch == "*" and i + 1 < len(expr) and expr[i + 1] == "*":
                tokens.append("**")
                i += 2
                continue
            tokens.append(ch)
        elif ch == "(":
            if buf:
                tokens.append(buf)
                buf = ""
            tokens.append("(")
        elif ch == ")":
            if buf:
                tokens.append(buf)
                buf = ""
            tokens.append(")")
        elif ch == "." or ch.isdigit() or (ch == "-" and (not buf and (not tokens or tokens[-1] in ("+", "-", "*", "/", "**", "(")))):
            buf += ch
        else:
            raise ValueError(f"Unexpected character: {ch!r}")
        i += 1
    if buf:
        tokens.append(buf)
    return tokens


def _parse_expr(tokens: list[str], pos: list[int]) -> float:
    """Recursive-descent parser: expr -> term ((+|-) term)*"""
    left = _parse_term(tokens, pos)
    while pos[0] < len(tokens) and tokens[pos[0]] in ("+", "-"):
        op = tokens[pos[0]]
        pos[0] += 1
        right = _parse_term(tokens, pos)
        left = _TOKEN_MAP[op](left, right)
    return left


def _parse_term(tokens: list[str], pos: list[int]) -> float:
    """term -> power ((*|/) power)*"""
    left = _parse_power(tokens, pos)
    while pos[0] < len(tokens) and tokens[pos[0]] in ("*", "/"):
        op = tokens[pos[0]]
        pos[0] += 1
        right = _parse_power(tokens, pos)
        left = _TOKEN_MAP[op](left, right)
    return left


def _parse_power(tokens: list[str], pos: list[int]) -> float:
    """power -> atom (** atom)*"""
    base = _parse_atom(tokens, pos)
    while pos[0] < len(tokens) and tokens[pos[0]] == "**":
        pos[0] += 1
        exponent = _parse_atom(tokens, pos)
        base = base ** exponent
    return base


def _parse_atom(tokens: list[str], pos: list[int]) -> float:
    """atom -> NUMBER | '(' expr ')'"""
    if pos[0] >= len(tokens):
        raise ValueError("Unexpected end of expression")
    tok = tokens[pos[0]]
    if tok == "(":
        pos[0] += 1
        val = _parse_expr(tokens, pos)
        if pos[0] >= len(tokens) or tokens[pos[0]] != ")":
            raise ValueError("Missing closing parenthesis")
        pos[0] += 1
        return val
    try:
        pos[0] += 1
        return float(tok)
    except ValueError:
        raise ValueError(f"Unexpected token: {tok!r}")


def safe_evaluate(expr: str) -> float:
    """Safely evaluate an infix arithmetic expression without eval."""
    tokens = _tokenize(expr)
    if not tokens:
        raise ValueError("Empty expression")
    pos: list[int] = [0]
    result = _parse_expr(tokens, pos)
    if pos[0] != len(tokens):
        raise ValueError(f"Trailing tokens at {tokens[pos[0]]!r}")
    return result


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _record(endpoint: str, input_data: Any, result: float) -> None:
    _history.append({"endpoint": endpoint, "input_data": input_data, "result": result})


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.get("/")
def serve_index() -> FileResponse:
    return FileResponse(_STATIC_DIR / "index.html", media_type="text/html")


@app.get("/static/{filename}")
def serve_static(filename: str) -> FileResponse:
    return FileResponse(_STATIC_DIR / filename, media_type="text/html")
=======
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


def _push_history(expression: str, result: float) -> None:
    _history.insert(0, {"expression": expression, "result": result})
    if len(_history) > HISTORY_LIMIT:
        _history.pop()


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/add")
<<<<<<< HEAD
def add(pair: NumberPair) -> Result:
    res = operator.add(pair.a, pair.b)
    _record("/add", {"a": pair.a, "b": pair.b}, res)
    return Result(result=res)


@app.post("/subtract")
def subtract(pair: NumberPair) -> Result:
    res = operator.sub(pair.a, pair.b)
    _record("/subtract", {"a": pair.a, "b": pair.b}, res)
    return Result(result=res)


@app.post("/multiply")
def multiply(pair: NumberPair) -> Result:
    res = operator.mul(pair.a, pair.b)
    _record("/multiply", {"a": pair.a, "b": pair.b}, res)
    return Result(result=res)


@app.post("/divide")
def divide(pair: NumberPair) -> Result:
    if pair.b == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed")
    res = operator.truediv(pair.a, pair.b)
    _record("/divide", {"a": pair.a, "b": pair.b}, res)
    return Result(result=res)


@app.post("/power")
def power(pair: NumberPair) -> Result:
    res = operator.pow(pair.a, pair.b)
    _record("/power", {"a": pair.a, "b": pair.b}, res)
    return Result(result=res)


@app.post("/calculate")
def calculate(expr: Expression) -> Result:
    try:
        res = safe_evaluate(expr.expression)
    except (ValueError, ZeroDivisionError) as exc:
        msg = "Division by zero is not allowed" if isinstance(exc, ZeroDivisionError) else str(exc)
        raise HTTPException(status_code=400, detail=msg)
    _record("/calculate", {"expression": expr.expression}, res)
    return Result(result=res)
=======
def add(body: Operand) -> Result:
    result = body.a + body.b
    _push_history(f"{body.a} + {body.b}", result)
    return Result(result=result)


@app.post("/subtract")
def subtract(body: Operand) -> Result:
    result = body.a - body.b
    _push_history(f"{body.a} - {body.b}", result)
    return Result(result=result)


@app.post("/multiply")
def multiply(body: Operand) -> Result:
    result = body.a * body.b
    _push_history(f"{body.a} * {body.b}", result)
    return Result(result=result)


@app.post("/divide")
def divide(body: Operand) -> Result:
    if body.b == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    result = body.a / body.b
    _push_history(f"{body.a} / {body.b}", result)
    return Result(result=result)


@app.post("/power")
def power(body: Operand) -> Result:
    result = body.a ** body.b
    _push_history(f"{body.a} ** {body.b}", result)
    return Result(result=result)


@app.post("/calculate")
def calculate(body: Expression) -> Result:
    try:
        result = parse_and_eval(body.expression)
    except ParseError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    _push_history(body.expression, result)
    return Result(result=result)
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3


@app.get("/history")
def history() -> list[HistoryEntry]:
    return [HistoryEntry(**entry) for entry in _history]
