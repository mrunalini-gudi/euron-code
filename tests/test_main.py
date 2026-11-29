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
    assert resp.status_code == 200
    assert resp.json()["result"] == 6.0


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
    assert resp.status_code == 200
    assert resp.json()["result"] == -6.0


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
    assert resp.status_code == 200
    assert resp.json()["result"] == 5.0


@pytest.mark.asyncio
async def test_calculate_precedence(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "2 + 3 * 4"})
    assert resp.status_code == 200
    assert resp.json()["result"] == 14.0


@pytest.mark.asyncio
async def test_calculate_parentheses(client: httpx.AsyncClient) -> None:
    resp = await client.post("/calculate", json={"expression": "(2 + 3) * 4"})
    assert resp.status_code == 200
    assert resp.json()["result"] == 20.0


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
    assert resp.status_code == 200
    assert resp.json()["result"] == 6.0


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
    assert resp.status_code == 200
    assert resp.json() == []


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
