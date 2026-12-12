"""Tests for the calculator API."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    import httpx


@pytest.mark.asyncio
async def test_health(client: httpx.AsyncClient) -> None:
    resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


class TestAdd:
    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (3, 5, 8),
            (3.5, 2.5, 6.0),
            (-2, 5, 3),
            (0, 0, 0),
            (-1.5, -2.5, -4.0),
        ],
    )
    async def test_add(
        self, client: httpx.AsyncClient, a: float, b: float, expected: float
    ) -> None:
        resp = await client.post("/add", json={"a": a, "b": b})
        assert resp.status_code == 200
        assert resp.json() == {"result": expected}

    @pytest.mark.parametrize("body", [{}, {"a": 3}, {"b": 5}, {"a": "x", "b": 5}])
    async def test_add_invalid(
        self, client: httpx.AsyncClient, body: dict
    ) -> None:
        resp = await client.post("/add", json=body)
        assert resp.status_code == 422


class TestSubtract:
    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [(10, 4, 6), (5, 10, -5), (0, 0, 0), (-3, -7, 4), (3.5, 1.5, 2.0)],
    )
    async def test_subtract(
        self, client: httpx.AsyncClient, a: float, b: float, expected: float
    ) -> None:
        resp = await client.post("/subtract", json={"a": a, "b": b})
        assert resp.status_code == 200
        assert resp.json() == {"result": expected}

    async def test_subtract_invalid(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/subtract", json={})
        assert resp.status_code == 422


class TestMultiply:
    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [(3, 4, 12), (-2, 5, -10), (0, 5, 0), (2.5, 4, 10.0), (-3, -3, 9)],
    )
    async def test_multiply(
        self, client: httpx.AsyncClient, a: float, b: float, expected: float
    ) -> None:
        resp = await client.post("/multiply", json={"a": a, "b": b})
        assert resp.status_code == 200
        assert resp.json() == {"result": expected}

    async def test_multiply_invalid(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/multiply", json={"a": "x", "b": 5})
        assert resp.status_code == 422


class TestDivide:
    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [(10, 2, 5), (7, 2, 3.5), (-10, 2, -5), (0, 5, 0), (3, 1, 3)],
    )
    async def test_divide(
        self, client: httpx.AsyncClient, a: float, b: float, expected: float
    ) -> None:
        resp = await client.post("/divide", json={"a": a, "b": b})
        assert resp.status_code == 200
        assert resp.json() == {"result": expected}

    async def test_divide_by_zero(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/divide", json={"a": 5, "b": 0})
        assert resp.status_code == 400
        assert "zero" in resp.json()["detail"].lower()

    async def test_divide_invalid(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/divide", json={})
        assert resp.status_code == 422


class TestPower:
    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [(2, 3, 8), (5, 0, 1), (2, -1, 0.5), (4, 0.5, 2.0), (10, 2, 100)],
    )
    async def test_power(
        self, client: httpx.AsyncClient, a: float, b: float, expected: float
    ) -> None:
        resp = await client.post("/power", json={"a": a, "b": b})
        assert resp.status_code == 200
        assert resp.json()["result"] == pytest.approx(expected)

    async def test_power_invalid(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/power", json={"a": "x", "b": 2})
        assert resp.status_code == 422


class TestCalculate:
    async def test_simple_addition(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/calculate", json={"expression": "2 + 3"})
        assert resp.status_code == 200
        assert resp.json() == {"result": 5}

    async def test_operator_precedence(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/calculate", json={"expression": "2 + 3 * 4"})
        assert resp.status_code == 200
        assert resp.json() == {"result": 14}

    async def test_parentheses(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/calculate", json={"expression": "(2 + 3) * 4"})
        assert resp.status_code == 200
        assert resp.json() == {"result": 20}

    async def test_division_by_zero(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/calculate", json={"expression": "5 / 0"})
        assert resp.status_code == 400

    async def test_invalid_expression(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/calculate", json={"expression": "2 +"})
        assert resp.status_code == 400

    async def test_empty_expression(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.post("/calculate", json={"expression": ""})
        assert resp.status_code == 400


class TestHistory:
    async def test_history_after_calculations(
        self, client: httpx.AsyncClient
    ) -> None:
        await client.post("/add", json={"a": 1, "b": 2})
        await client.post("/multiply", json={"a": 3, "b": 4})
        resp = await client.get("/history")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) == 2
        assert data[0]["expression"] == "3 * 4"
        assert data[0]["result"] == 12
        assert data[1]["expression"] == "1 + 2"
        assert data[1]["result"] == 3

    async def test_history_limit(
        self, client: httpx.AsyncClient
    ) -> None:
        for i in range(25):
            await client.post("/add", json={"a": i, "b": 0})
        resp = await client.get("/history")
        assert resp.status_code == 200
        assert len(resp.json()) == 20

    async def test_history_empty(
        self, client: httpx.AsyncClient
    ) -> None:
        resp = await client.get("/history")
        assert resp.status_code == 200
        assert resp.json() == []


class TestUnaryMinus:
    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("-3 + 2", -1),
            ("2 * -3", -6),
            ("-(2 + 3)", -5),
            ("-3", -3),
            ("--3", 3),
            ("+3 - -2", 5),
            ("-2 ** 2", -4),
            ("(-2) ** 2", 4),
            ("2 ** -1", 0.5),
            ("2 ** 3 ** 2", 512),
        ],
    )
    async def test_unary_minus(
        self, client: httpx.AsyncClient, expression: str, expected: float
    ) -> None:
        resp = await client.post("/calculate", json={"expression": expression})
        assert resp.status_code == 200
        assert resp.json() == {"result": expected}
