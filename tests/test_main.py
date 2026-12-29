import io
import json
import logging

import pytest
from httpx import ASGITransport, AsyncClient

from app.core.logging import JsonFormatter
from app.main import app


@pytest.mark.asyncio
async def test_root():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_info_logs_of_any_app_module_are_emitted_once(monkeypatch):
    handlers = [
        h for h in logging.getLogger("app").handlers if isinstance(h.formatter, JsonFormatter)
    ]
    assert len(handlers) == 1
    stream = io.StringIO()
    monkeypatch.setattr(handlers[0], "stream", stream)
    logging.getLogger("app.some.module").info("hello")
    lines = stream.getvalue().splitlines()
    assert len(lines) == 1
    assert json.loads(lines[0])["message"] == "hello"
