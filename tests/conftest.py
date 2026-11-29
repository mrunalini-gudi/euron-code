"""Pytest fixtures for the calculator API — adapted from euron-sde-team/euron-open-smart-router (MIT)."""

from __future__ import annotations

import httpx
import pytest
import pytest_asyncio

from app.main import app, _history


@pytest_asyncio.fixture(autouse=True)
def _clear_history() -> None:
    _history.clear()


@pytest_asyncio.fixture
async def client() -> httpx.AsyncClient:
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://testserver"
    ) as c:
        yield c
