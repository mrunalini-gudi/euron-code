<<<<<<< HEAD
"""Calculator API tests — adapted from euron-sde-team/euron-open-smart-router (MIT).

Adapted integration-test pattern: httpx.AsyncClient with ASGITransport to hit
FastAPI endpoints without a running server.
"""

from __future__ import annotations

import httpx
import pytest
import pytest_asyncio

from tests.conftest import client  # noqa: F401  -- fixture used by pytest


# ---------------------------------------------------------------------------
# Health
# ---------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_health(client: httpx.AsyncClient) -> None:
    resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


# ---------------------------------------------------------------------------
# Arithmetic endpoints
# ---------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_add(client: httpx.AsyncClient) -> None:
    resp = await client.post("/add", json={"a": 2, "b": 3})
    assert resp.status_code == 200
    assert resp.json()["result"] == 5.0


@pytest.mark.asyncio
async def test_subtract(client: httpx.AsyncClient) -> None:
    resp = await client.post("/subtract", json={"a": 10, "b": 4})
=======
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
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3
    assert resp.status_code == 200
    assert resp.json()["result"] == 6.0


<<<<<<< HEAD
@pytest.mark.asyncio
async def test_multiply(client: httpx.AsyncClient) -> None:
    resp = await client.post("/multiply", json={"a": 3, "b": 7})
    assert resp.status_code == 200
    assert resp.json()["result"] == 21.0


@pytest.mark.asyncio
async def test_divide(client: httpx.AsyncClient) -> None:
    resp = await client.post("/divide", json={"a": 10, "b": 2})
    assert resp.status_code == 200
    assert resp.json()["result"] == 5.0


@pytest.mark.asyncio
async def test_divide_by_zero(client: httpx.AsyncClient) -> None:
    resp = await client.post("/divide", json={"a": 1, "b": 0})
    assert resp.status_code == 400
    assert "division by zero" in resp.json()["detail"].lower()


@pytest.mark.asyncio
async def test_power(client: httpx.AsyncClient) -> None:
    resp = await client.post("/power", json={"a": 2, "b": 8})
    assert resp.status_code == 200
    assert resp.json()["result"] == 256.0


@pytest.mark.asyncio
async def test_arithmetic_negative_numbers(client: httpx.AsyncClient) -> None:
    resp = await client.post("/add", json={"a": -3.5, "b": -2.5})
=======
def test_subtract_negative_result() -> None:
    resp = client.post("/subtract", json={"a": 2, "b": 8})
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3
    assert resp.status_code == 200
    assert resp.json()["result"] == -6.0


<<<<<<< HEAD
@pytest.mark.asyncio
async def test_arithmetic_floats(client: httpx.AsyncClient) -> None:
    resp = await client.post("/divide", json={"a": 7.5, "b": 2.5})
    assert resp.status_code == 200
    assert resp.json()["result"] == 3.0


# ---------------------------------------------------------------------------
# Input validation — non-numbers rejected
# ---------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_non_number_rejected(client: httpx.AsyncClient) -> None:
    resp = await client.post("/add", json={"a": "two", "b": 3})
    assert resp.status_code == 422  # Pydantic validation error


@pytest.mark.asyncio
async def test_missing_field_rejected(client: httpx.AsyncClient) -> None:
    resp = await client.post("/add", json={"a": 2})
    assert resp.status_code == 422


# ---------------------------------------------------------------------------
# Calculate endpoint — safe expression parser
# ---------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_calculate_simple_add(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "2 + 3"})
=======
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
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3
    assert resp.status_code == 200
    assert resp.json()["result"] == 5.0


<<<<<<< HEAD
@pytest.mark.asyncio
async def test_calculate_precedence(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "2 + 3 * 4"})
    assert resp.status_code == 200
    assert resp.json()["result"] == 14.0


@pytest.mark.asyncio
async def test_calculate_parentheses(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "(2 + 3) * 4"})
=======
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
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3
    assert resp.status_code == 200
    assert resp.json()["result"] == 20.0


<<<<<<< HEAD
@pytest.mark.asyncio
async def test_calculate_power(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "2 ** 10"})
    assert resp.status_code == 200
    assert resp.json()["result"] == 1024.0


@pytest.mark.asyncio
async def test_calculate_division_by_zero(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "1 / 0"})
    assert resp.status_code == 400


@pytest.mark.asyncio
async def test_calculate_invalid_expression(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "2 +"})
    assert resp.status_code == 400


@pytest.mark.asyncio
async def test_calculate_empty_expression(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "   "})
    assert resp.status_code == 400


@pytest.mark.asyncio
async def test_calculate_missing_field(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={})
    assert resp.status_code == 422


@pytest.mark.asyncio
async def test_calculate_nested_parentheses(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "((3 + 2) * (4 - 1)) / 5"})
    assert resp.status_code == 200
    assert resp.json()["result"] == 3.0


@pytest.mark.asyncio
async def test_calculate_mixed_operations(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "10 - 2 * 3 + 4 / 2"})
=======
def test_calculate_mixed() -> None:
    resp = client.post("/calculate", json={"expression": "(1 + 2) * (3 - 1)"})
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3
    assert resp.status_code == 200
    assert resp.json()["result"] == 6.0


<<<<<<< HEAD
@pytest.mark.asyncio
async def test_calculate_invalid_char(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "2 @ 3"})
    assert resp.status_code == 400


# ---------------------------------------------------------------------------
# History endpoint
# ---------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_history_initially_empty(client: httpx.AsyncClient) -> None:
    resp = await client.get("/history")
=======
# ---------------------------------------------------------------------------
# GET /history
# ---------------------------------------------------------------------------

def test_history_empty() -> None:
    _clear_history()
    resp = client.get("/history")
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3
    assert resp.status_code == 200
    assert resp.json() == []


<<<<<<< HEAD
@pytest.mark.asyncio
async def test_history_records_calculations(client: httpx.AsyncClient) -> None:
    await client.post("/add", json={"a": 1, "b": 2})
    await client.post("/subtract", json={"a": 10, "b": 3})
    resp = await client.get("/history")
    assert resp.status_code == 200
    entries = resp.json()
    assert len(entries) == 2
    assert entries[0]["endpoint"] == "/add"
    assert entries[0]["result"] == 3.0
    assert entries[1]["endpoint"] == "/subtract"
    assert entries[1]["result"] == 7.0


@pytest.mark.asyncio
async def test_history_keeps_last_20(client: httpx.AsyncClient) -> None:
    for i in range(25):
        await client.post("/add", json={"a": i, "b": 1})
    resp = await client.get("/history")
    entries = resp.json()
    assert len(entries) == 20
    # First entry should be i=5 (the 6th call, since first 5 are evicted)
    assert entries[0]["input_data"]["a"] == 5


@pytest.mark.asyncio
async def test_history_includes_calculate(client: httpx.AsyncClient) -> None:
    await client.post("/calculate", json={"expression": "5 + 3"})
    resp = await client.get("/history")
    entries = resp.json()
    assert len(entries) == 1
    assert entries[0]["endpoint"] == "/calculate"
    assert entries[0]["result"] == 8.0
=======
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
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3
