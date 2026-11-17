"""Tests for all calculator endpoints — uses FastAPI TestClient (no server needed)."""

from fastapi.testclient import TestClient
from app.main import app, _history

client = TestClient(app)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _clear_history() -> None:
    _history.clear()


# ---------------------------------------------------------------------------
# GET /health
# ---------------------------------------------------------------------------

def test_health() -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


# ---------------------------------------------------------------------------
# POST /add
# ---------------------------------------------------------------------------

def test_add() -> None:
    resp = client.post("/add", json={"a": 3, "b": 4})
    assert resp.status_code == 200
    assert resp.json()["result"] == 7.0


def test_add_floats() -> None:
    resp = client.post("/add", json={"a": 2.5, "b": 3.1})
    assert resp.status_code == 200
    assert abs(resp.json()["result"] - 5.6) < 1e-9


def test_add_negative() -> None:
    resp = client.post("/add", json={"a": -1, "b": -2})
    assert resp.status_code == 200
    assert resp.json()["result"] == -3.0


def test_add_missing_field() -> None:
    resp = client.post("/add", json={"a": 3})
    assert resp.status_code == 422  # Pydantic validation


def test_add_non_number() -> None:
    resp = client.post("/add", json={"a": "hello", "b": 4})
    assert resp.status_code == 422


# ---------------------------------------------------------------------------
# POST /subtract
# ---------------------------------------------------------------------------

def test_subtract() -> None:
    resp = client.post("/subtract", json={"a": 10, "b": 4})
    assert resp.status_code == 200
    assert resp.json()["result"] == 6.0


def test_subtract_negative_result() -> None:
    resp = client.post("/subtract", json={"a": 2, "b": 8})
    assert resp.status_code == 200
    assert resp.json()["result"] == -6.0


# ---------------------------------------------------------------------------
# POST /multiply
# ---------------------------------------------------------------------------

def test_multiply() -> None:
    resp = client.post("/multiply", json={"a": 3, "b": 4})
    assert resp.status_code == 200
    assert resp.json()["result"] == 12.0


def test_multiply_by_zero() -> None:
    resp = client.post("/multiply", json={"a": 3, "b": 0})
    assert resp.status_code == 200
    assert resp.json()["result"] == 0.0


# ---------------------------------------------------------------------------
# POST /divide
# ---------------------------------------------------------------------------

def test_divide() -> None:
    resp = client.post("/divide", json={"a": 10, "b": 2})
    assert resp.status_code == 200
    assert resp.json()["result"] == 5.0


def test_divide_floats() -> None:
    resp = client.post("/divide", json={"a": 7, "b": 2})
    assert resp.status_code == 200
    assert abs(resp.json()["result"] - 3.5) < 1e-9


def test_divide_by_zero() -> None:
    resp = client.post("/divide", json={"a": 10, "b": 0})
    assert resp.status_code == 400
    assert "zero" in resp.json()["detail"].lower()


# ---------------------------------------------------------------------------
# POST /power
# ---------------------------------------------------------------------------

def test_power() -> None:
    resp = client.post("/power", json={"a": 2, "b": 8})
    assert resp.status_code == 200
    assert resp.json()["result"] == 256.0


def test_power_zero_exponent() -> None:
    resp = client.post("/power", json={"a": 5, "b": 0})
    assert resp.status_code == 200
    assert resp.json()["result"] == 1.0


def test_power_negative_exponent() -> None:
    resp = client.post("/power", json={"a": 2, "b": -1})
    assert resp.status_code == 200
    assert abs(resp.json()["result"] - 0.5) < 1e-9


# ---------------------------------------------------------------------------
# POST /calculate  (safe expression parser)
# ---------------------------------------------------------------------------

def test_calculate_simple() -> None:
    resp = client.post("/calculate", json={"expression": "2 + 3"})
    assert resp.status_code == 200
    assert abs(resp.json()["result"] - 5.0) < 1e-9


def test_calculate_precedence() -> None:
    resp = client.post("/calculate", json={"expression": "2 + 3 * 4"})
    assert resp.status_code == 200
    assert abs(resp.json()["result"] - 14.0) < 1e-9  # 2 + (3*4)


def test_calculate_parens() -> None:
    resp = client.post("/calculate", json={"expression": "(2 + 3) * 4"})
    assert resp.status_code == 200
    assert abs(resp.json()["result"] - 20.0) < 1e-9


def test_calculate_subtraction() -> None:
    resp = client.post("/calculate", json={"expression": "10 - 3"})
    assert resp.status_code == 200
    assert resp.json()["result"] == 7.0


def test_calculate_division() -> None:
    resp = client.post("/calculate", json={"expression": "10 / 2"})
    assert resp.status_code == 200
    assert resp.json()["result"] == 5.0


def test_calculate_power() -> None:
    resp = client.post("/calculate", json={"expression": "2 ** 8"})
    assert resp.status_code == 200
    assert resp.json()["result"] == 256.0


def test_calculate_complex() -> None:
    resp = client.post("/calculate", json={"expression": "1 + 2 * 3 - 4 / 2"})
    assert resp.status_code == 200
    assert abs(resp.json()["result"] - 5.0) < 1e-9  # 1 + 6 - 2


def test_calculate_division_by_zero() -> None:
    resp = client.post("/calculate", json={"expression": "1 / 0"})
    assert resp.status_code == 400
    assert "zero" in resp.json()["detail"].lower()


def test_calculate_missing_field() -> None:
    resp = client.post("/calculate", json={})
    assert resp.status_code == 422


def test_calculate_empty_expression() -> None:
    resp = client.post("/calculate", json={"expression": ""})
    assert resp.status_code == 400


def test_calculate_nested_parens() -> None:
    resp = client.post("/calculate", json={"expression": "((3 + 2) * 4)"})
    assert resp.status_code == 200
    assert resp.json()["result"] == 20.0


def test_calculate_mixed() -> None:
    resp = client.post("/calculate", json={"expression": "(1 + 2) * (3 - 1)"})
    assert resp.status_code == 200
    assert resp.json()["result"] == 6.0


# ---------------------------------------------------------------------------
# GET /history
# ---------------------------------------------------------------------------

def test_history_empty() -> None:
    _clear_history()
    resp = client.get("/history")
    assert resp.status_code == 200
    assert resp.json() == []


def test_history_records_calculations() -> None:
    _clear_history()
    client.post("/add", json={"a": 1, "b": 2})
    client.post("/subtract", json={"a": 10, "b": 3})
    resp = client.get("/history")
    assert resp.status_code == 200
    entries = resp.json()
    assert len(entries) == 2
    # Most recent first
    assert entries[0]["expression"] == "10.0 - 3.0"
    assert entries[0]["result"] == 7.0
    assert entries[1]["expression"] == "1.0 + 2.0"
    assert entries[1]["result"] == 3.0


def test_history_keeps_last_20() -> None:
    _clear_history()
    for i in range(25):
        client.post("/add", json={"a": i, "b": 1})
    resp = client.get("/history")
    assert resp.status_code == 200
    entries = resp.json()
    assert len(entries) == 20
    # Most recent is 24 + 1
    assert entries[0]["result"] == 25.0
    # Oldest kept is 5 + 1 (since 0-4 were pushed out)
    assert entries[19]["result"] == 6.0


def test_history_records_calculate() -> None:
    _clear_history()
    client.post("/calculate", json={"expression": "2 ** 10"})
    resp = client.get("/history")
    assert resp.status_code == 200
    entries = resp.json()
    assert len(entries) == 1
    assert entries[0]["expression"] == "2 ** 10"
    assert entries[0]["result"] == 1024.0
